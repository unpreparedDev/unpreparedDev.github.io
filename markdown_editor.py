#!/usr/bin/env python3
"""
Markdown Editor - A Word-like editor for markdown files
Perfect for editing blog posts with live preview and formatting tools
"""

import tkinter as tk
from tkinter import ttk, filedialog, messagebox, font
import tkinter.scrolledtext as scrolledtext
import markdown
import os
import re
from datetime import datetime
import webbrowser
import tempfile

class MarkdownEditor:
    def __init__(self, root):
        self.root = root
        self.root.title("Markdown Editor - Unprepared Developer Blog")
        self.root.geometry("1400x800")
        
        # File management
        self.current_file = None
        self.file_modified = False
        
        # Configure styles
        self.setup_styles()
        
        # Create menu
        self.create_menu()
        
        # Create toolbar
        self.create_toolbar()
        
        # Create main interface
        self.create_main_interface()
        
        # Bind events
        self.bind_events()
        
        # Set initial state
        self.update_title()
        
    def setup_styles(self):
        """Configure fonts and styles"""
        self.editor_font = font.Font(family="Consolas", size=12)
        self.preview_font = font.Font(family="Arial", size=11)
        
    def setup_preview_styles(self):
        """Configure preview text styles"""
        # Heading styles
        self.preview.tag_configure("h1", font=("Arial", 20, "bold"), spacing1=10, spacing3=10)
        self.preview.tag_configure("h2", font=("Arial", 16, "bold"), spacing1=8, spacing3=8)
        self.preview.tag_configure("h3", font=("Arial", 14, "bold"), spacing1=6, spacing3=6)
        self.preview.tag_configure("h4", font=("Arial", 12, "bold"), spacing1=4, spacing3=4)
        self.preview.tag_configure("h5", font=("Arial", 11, "bold"), spacing1=2, spacing3=2)
        self.preview.tag_configure("h6", font=("Arial", 10, "bold"), spacing1=2, spacing3=2)
        
        # Text styles
        self.preview.tag_configure("bold", font=("Arial", 11, "bold"))
        self.preview.tag_configure("italic", font=("Arial", 11, "italic"))
        self.preview.tag_configure("code", font=("Consolas", 10), background="#f4f4f4", 
                                 relief="solid", borderwidth=1)
        self.preview.tag_configure("code_block", font=("Consolas", 10), background="#f8f8f8",
                                 relief="solid", borderwidth=1, lmargin1=20, lmargin2=20,
                                 spacing1=5, spacing3=5)
        
        # List styles
        self.preview.tag_configure("bullet", lmargin1=20, lmargin2=40)
        self.preview.tag_configure("numbered", lmargin1=20, lmargin2=40)
        
        # Quote style
        self.preview.tag_configure("quote", lmargin1=20, lmargin2=20, background="#f9f9f9",
                                 relief="solid", borderwidth=1, spacing1=5, spacing3=5)
        
        # Link style
        self.preview.tag_configure("link", foreground="blue", underline=True)
        
        # Paragraph spacing
        self.preview.tag_configure("paragraph", spacing3=8)
        
    def create_menu(self):
        """Create the menu bar"""
        menubar = tk.Menu(self.root)
        self.root.config(menu=menubar)
        
        # File menu
        file_menu = tk.Menu(menubar, tearoff=0)
        menubar.add_cascade(label="File", menu=file_menu)
        file_menu.add_command(label="New", command=self.new_file, accelerator="Ctrl+N")
        file_menu.add_command(label="Open", command=self.open_file, accelerator="Ctrl+O")
        file_menu.add_command(label="Save", command=self.save_file, accelerator="Ctrl+S")
        file_menu.add_command(label="Save As", command=self.save_as_file, accelerator="Ctrl+Shift+S")
        file_menu.add_separator()
        file_menu.add_command(label="Exit", command=self.exit_application)
        
        # Edit menu
        edit_menu = tk.Menu(menubar, tearoff=0)
        menubar.add_cascade(label="Edit", menu=edit_menu)
        edit_menu.add_command(label="Undo", command=self.undo, accelerator="Ctrl+Z")
        edit_menu.add_command(label="Redo", command=self.redo, accelerator="Ctrl+Y")
        edit_menu.add_separator()
        edit_menu.add_command(label="Cut", command=self.cut, accelerator="Ctrl+X")
        edit_menu.add_command(label="Copy", command=self.copy, accelerator="Ctrl+C")
        edit_menu.add_command(label="Paste", command=self.paste, accelerator="Ctrl+V")
        edit_menu.add_separator()
        edit_menu.add_command(label="Find", command=self.find_text, accelerator="Ctrl+F")
        
        # Format menu
        format_menu = tk.Menu(menubar, tearoff=0)
        menubar.add_cascade(label="Format", menu=format_menu)
        format_menu.add_command(label="Bold", command=self.format_bold, accelerator="Ctrl+B")
        format_menu.add_command(label="Italic", command=self.format_italic, accelerator="Ctrl+I")
        format_menu.add_command(label="Code", command=self.format_code, accelerator="Ctrl+`")
        format_menu.add_separator()
        format_menu.add_command(label="Heading 1", command=lambda: self.format_heading(1))
        format_menu.add_command(label="Heading 2", command=lambda: self.format_heading(2))
        format_menu.add_command(label="Heading 3", command=lambda: self.format_heading(3))
        format_menu.add_separator()
        format_menu.add_command(label="Bullet List", command=self.format_bullet_list)
        format_menu.add_command(label="Numbered List", command=self.format_numbered_list)
        format_menu.add_command(label="Link", command=self.format_link, accelerator="Ctrl+K")
        
        # View menu
        view_menu = tk.Menu(menubar, tearoff=0)
        menubar.add_cascade(label="View", menu=view_menu)
        view_menu.add_command(label="Toggle Preview", command=self.toggle_preview, accelerator="F5")
        view_menu.add_command(label="Preview in Browser", command=self.preview_in_browser, accelerator="Ctrl+F5")
        
        # Blog menu
        blog_menu = tk.Menu(menubar, tearoff=0)
        menubar.add_cascade(label="Blog", menu=blog_menu)
        blog_menu.add_command(label="New Blog Post", command=self.new_blog_post)
        blog_menu.add_command(label="New Journal Entry", command=self.new_journal_entry)
        blog_menu.add_command(label="Insert Date", command=self.insert_date)
        
    def create_toolbar(self):
        """Create the formatting toolbar"""
        toolbar = ttk.Frame(self.root)
        toolbar.pack(side=tk.TOP, fill=tk.X, padx=5, pady=5)
        
        # File operations
        ttk.Button(toolbar, text="New", command=self.new_file, width=8).pack(side=tk.LEFT, padx=2)
        ttk.Button(toolbar, text="Open", command=self.open_file, width=8).pack(side=tk.LEFT, padx=2)
        ttk.Button(toolbar, text="Save", command=self.save_file, width=8).pack(side=tk.LEFT, padx=2)
        
        ttk.Separator(toolbar, orient=tk.VERTICAL).pack(side=tk.LEFT, fill=tk.Y, padx=10)
        
        # Formatting
        ttk.Button(toolbar, text="B", command=self.format_bold, width=3).pack(side=tk.LEFT, padx=2)
        ttk.Button(toolbar, text="I", command=self.format_italic, width=3).pack(side=tk.LEFT, padx=2)
        ttk.Button(toolbar, text="Code", command=self.format_code, width=6).pack(side=tk.LEFT, padx=2)
        
        ttk.Separator(toolbar, orient=tk.VERTICAL).pack(side=tk.LEFT, fill=tk.Y, padx=10)
        
        # Headings
        ttk.Button(toolbar, text="H1", command=lambda: self.format_heading(1), width=4).pack(side=tk.LEFT, padx=2)
        ttk.Button(toolbar, text="H2", command=lambda: self.format_heading(2), width=4).pack(side=tk.LEFT, padx=2)
        ttk.Button(toolbar, text="H3", command=lambda: self.format_heading(3), width=4).pack(side=tk.LEFT, padx=2)
        
        ttk.Separator(toolbar, orient=tk.VERTICAL).pack(side=tk.LEFT, fill=tk.Y, padx=10)
        
        # Lists and links
        ttk.Button(toolbar, text="• List", command=self.format_bullet_list, width=8).pack(side=tk.LEFT, padx=2)
        ttk.Button(toolbar, text="1. List", command=self.format_numbered_list, width=8).pack(side=tk.LEFT, padx=2)
        ttk.Button(toolbar, text="Link", command=self.format_link, width=6).pack(side=tk.LEFT, padx=2)
        
        ttk.Separator(toolbar, orient=tk.VERTICAL).pack(side=tk.LEFT, fill=tk.Y, padx=10)
        
        # Preview
        ttk.Button(toolbar, text="Preview", command=self.toggle_preview, width=8).pack(side=tk.LEFT, padx=2)
        
    def create_main_interface(self):
        """Create the main editing interface"""
        # Create paned window for editor and preview
        self.paned_window = ttk.PanedWindow(self.root, orient=tk.HORIZONTAL)
        self.paned_window.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)
        
        # Editor frame
        editor_frame = ttk.Frame(self.paned_window)
        self.paned_window.add(editor_frame, weight=1)
        
        # Editor with line numbers
        editor_container = ttk.Frame(editor_frame)
        editor_container.pack(fill=tk.BOTH, expand=True)
        
        # Line numbers
        self.line_numbers = tk.Text(editor_container, width=4, padx=3, takefocus=0,
                                   border=0, state='disabled', wrap='none',
                                   font=self.editor_font, bg='#f0f0f0')
        self.line_numbers.pack(side=tk.LEFT, fill=tk.Y)
        
        # Editor text widget
        self.editor = scrolledtext.ScrolledText(editor_container, wrap=tk.WORD,
                                              font=self.editor_font, undo=True,
                                              maxundo=50, tabs="4c")
        self.editor.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        
        # Preview frame (initially hidden)
        self.preview_frame = ttk.Frame(self.paned_window)
        self.preview_visible = False
        
        # Preview HTML widget
        preview_container = ttk.Frame(self.preview_frame)
        preview_container.pack(fill=tk.BOTH, expand=True)
        
        ttk.Label(preview_container, text="Preview", font=("Arial", 12, "bold")).pack(pady=5)
        
        try:
            import tkinter.html as html
            # Try to use HTML widget if available
            self.preview = html.HTMLText(preview_container, wrap=tk.WORD, state='disabled', bg='white')
        except ImportError:
            # Fallback to rich text widget with better formatting
            self.preview = tk.Text(preview_container, wrap=tk.WORD, state='disabled', bg='white',
                                 font=self.preview_font, padx=10, pady=10)
            
        self.preview.pack(fill=tk.BOTH, expand=True)
        
        # Configure text tags for styling
        self.setup_preview_styles()
        
        # Status bar
        self.status_bar = ttk.Frame(self.root)
        self.status_bar.pack(side=tk.BOTTOM, fill=tk.X)
        
        self.status_label = ttk.Label(self.status_bar, text="Ready")
        self.status_label.pack(side=tk.LEFT, padx=5)
        
        self.cursor_position = ttk.Label(self.status_bar, text="Line 1, Col 1")
        self.cursor_position.pack(side=tk.RIGHT, padx=5)
        
    def bind_events(self):
        """Bind keyboard shortcuts and events"""
        # File operations
        self.root.bind('<Control-n>', lambda e: self.new_file())
        self.root.bind('<Control-o>', lambda e: self.open_file())
        self.root.bind('<Control-s>', lambda e: self.save_file())
        self.root.bind('<Control-S>', lambda e: self.save_as_file())
        
        # Edit operations
        self.root.bind('<Control-z>', lambda e: self.undo())
        self.root.bind('<Control-y>', lambda e: self.redo())
        self.root.bind('<Control-f>', lambda e: self.find_text())
        
        # Format operations
        self.root.bind('<Control-b>', lambda e: self.format_bold())
        self.root.bind('<Control-i>', lambda e: self.format_italic())
        self.root.bind('<Control-grave>', lambda e: self.format_code())
        self.root.bind('<Control-k>', lambda e: self.format_link())
        
        # View operations
        self.root.bind('<F5>', lambda e: self.toggle_preview())
        self.root.bind('<Control-F5>', lambda e: self.preview_in_browser())
        
        # Text change events
        self.editor.bind('<KeyRelease>', self.on_text_change)
        self.editor.bind('<Button-1>', self.on_cursor_move)
        self.editor.bind('<KeyPress>', self.on_cursor_move)
        
        # Window close event
        self.root.protocol("WM_DELETE_WINDOW", self.exit_application)
        
    def on_text_change(self, event=None):
        """Handle text changes"""
        self.file_modified = True
        self.update_title()
        self.update_line_numbers()
        self.update_cursor_position()
        if self.preview_visible:
            self.update_preview()
            
    def on_cursor_move(self, event=None):
        """Handle cursor movement"""
        self.root.after_idle(self.update_cursor_position)
        
    def update_line_numbers(self):
        """Update line numbers display"""
        self.line_numbers.config(state='normal')
        self.line_numbers.delete('1.0', tk.END)
        
        content = self.editor.get('1.0', tk.END)
        lines = content.count('\n')
        
        line_numbers_string = '\n'.join(str(i) for i in range(1, lines + 1))
        self.line_numbers.insert('1.0', line_numbers_string)
        self.line_numbers.config(state='disabled')
        
    def update_cursor_position(self):
        """Update cursor position in status bar"""
        cursor_pos = self.editor.index(tk.INSERT)
        line, col = cursor_pos.split('.')
        self.cursor_position.config(text=f"Line {line}, Col {int(col)+1}")
        
    def update_title(self):
        """Update window title"""
        title = "Markdown Editor - "
        if self.current_file:
            title += os.path.basename(self.current_file)
        else:
            title += "Untitled"
        if self.file_modified:
            title += " *"
        title += " - Unprepared Developer Blog"
        self.root.title(title)
        
    def update_status(self, message):
        """Update status bar message"""
        self.status_label.config(text=message)
        self.root.after(3000, lambda: self.status_label.config(text="Ready"))
        
    # File operations
    def new_file(self):
        """Create a new file"""
        if self.check_unsaved_changes():
            self.editor.delete('1.0', tk.END)
            self.current_file = None
            self.file_modified = False
            self.update_title()
            self.update_line_numbers()
            self.update_status("New file created")
            
    def open_file(self):
        """Open an existing file"""
        if self.check_unsaved_changes():
            file_path = filedialog.askopenfilename(
                title="Open Markdown File",
                filetypes=[("Markdown files", "*.md"), ("Text files", "*.txt"), ("All files", "*.*")]
            )
            if file_path:
                try:
                    with open(file_path, 'r', encoding='utf-8') as file:
                        content = file.read()
                    self.editor.delete('1.0', tk.END)
                    self.editor.insert('1.0', content)
                    self.current_file = file_path
                    self.file_modified = False
                    self.update_title()
                    self.update_line_numbers()
                    self.update_status(f"Opened {os.path.basename(file_path)}")
                except Exception as e:
                    messagebox.showerror("Error", f"Could not open file: {str(e)}")
                    
    def save_file(self):
        """Save the current file"""
        if self.current_file:
            try:
                content = self.editor.get('1.0', tk.END + '-1c')
                with open(self.current_file, 'w', encoding='utf-8') as file:
                    file.write(content)
                self.file_modified = False
                self.update_title()
                self.update_status(f"Saved {os.path.basename(self.current_file)}")
            except Exception as e:
                messagebox.showerror("Error", f"Could not save file: {str(e)}")
        else:
            self.save_as_file()
            
    def save_as_file(self):
        """Save the file with a new name"""
        file_path = filedialog.asksaveasfilename(
            title="Save Markdown File",
            defaultextension=".md",
            filetypes=[("Markdown files", "*.md"), ("Text files", "*.txt"), ("All files", "*.*")]
        )
        if file_path:
            try:
                content = self.editor.get('1.0', tk.END + '-1c')
                with open(file_path, 'w', encoding='utf-8') as file:
                    file.write(content)
                self.current_file = file_path
                self.file_modified = False
                self.update_title()
                self.update_status(f"Saved as {os.path.basename(file_path)}")
            except Exception as e:
                messagebox.showerror("Error", f"Could not save file: {str(e)}")
                
    def check_unsaved_changes(self):
        """Check if there are unsaved changes"""
        if self.file_modified:
            result = messagebox.askyesnocancel(
                "Unsaved Changes",
                "You have unsaved changes. Do you want to save them?"
            )
            if result is True:
                self.save_file()
                return not self.file_modified
            elif result is False:
                return True
            else:
                return False
        return True
        
    def exit_application(self):
        """Exit the application"""
        if self.check_unsaved_changes():
            self.root.destroy()
            
    # Edit operations
    def undo(self):
        """Undo last action"""
        try:
            self.editor.edit_undo()
        except tk.TclError:
            pass
            
    def redo(self):
        """Redo last action"""
        try:
            self.editor.edit_redo()
        except tk.TclError:
            pass
            
    def cut(self):
        """Cut selected text"""
        try:
            self.editor.event_generate("<<Cut>>")
        except tk.TclError:
            pass
            
    def copy(self):
        """Copy selected text"""
        try:
            self.editor.event_generate("<<Copy>>")
        except tk.TclError:
            pass
            
    def paste(self):
        """Paste text from clipboard"""
        try:
            self.editor.event_generate("<<Paste>>")
        except tk.TclError:
            pass
            
    def find_text(self):
        """Open find dialog"""
        find_window = tk.Toplevel(self.root)
        find_window.title("Find")
        find_window.geometry("300x100")
        find_window.transient(self.root)
        find_window.grab_set()
        
        ttk.Label(find_window, text="Find:").pack(pady=5)
        
        find_entry = ttk.Entry(find_window, width=30)
        find_entry.pack(pady=5)
        find_entry.focus()
        
        def find_next():
            search_term = find_entry.get()
            if search_term:
                start_pos = self.editor.index(tk.INSERT)
                pos = self.editor.search(search_term, start_pos, tk.END)
                if pos:
                    self.editor.mark_set(tk.INSERT, pos)
                    self.editor.see(tk.INSERT)
                    self.editor.tag_remove(tk.SEL, '1.0', tk.END)
                    end_pos = f"{pos}+{len(search_term)}c"
                    self.editor.tag_add(tk.SEL, pos, end_pos)
                else:
                    messagebox.showinfo("Find", "Text not found")
                    
        ttk.Button(find_window, text="Find Next", command=find_next).pack(pady=5)
        
        find_entry.bind('<Return>', lambda e: find_next())
        
    # Format operations
    def get_selected_text_range(self):
        """Get the range of selected text"""
        try:
            start = self.editor.index(tk.SEL_FIRST)
            end = self.editor.index(tk.SEL_LAST)
            return start, end
        except tk.TclError:
            # No selection, use cursor position
            cursor = self.editor.index(tk.INSERT)
            return cursor, cursor
            
    def format_bold(self):
        """Format selected text as bold"""
        try:
            start, end = self.get_selected_text_range()
            selected_text = self.editor.get(start, end)
            if selected_text:
                formatted_text = f"**{selected_text}**"
                self.editor.delete(start, end)
                self.editor.insert(start, formatted_text)
            else:
                self.editor.insert(tk.INSERT, "****")
                # Move cursor between asterisks
                cursor_pos = self.editor.index(tk.INSERT)
                line, col = cursor_pos.split('.')
                new_pos = f"{line}.{int(col)-2}"
                self.editor.mark_set(tk.INSERT, new_pos)
        except tk.TclError:
            pass
            
    def format_italic(self):
        """Format selected text as italic"""
        try:
            start, end = self.get_selected_text_range()
            selected_text = self.editor.get(start, end)
            if selected_text:
                formatted_text = f"*{selected_text}*"
                self.editor.delete(start, end)
                self.editor.insert(start, formatted_text)
            else:
                self.editor.insert(tk.INSERT, "**")
                # Move cursor between asterisks
                cursor_pos = self.editor.index(tk.INSERT)
                line, col = cursor_pos.split('.')
                new_pos = f"{line}.{int(col)-1}"
                self.editor.mark_set(tk.INSERT, new_pos)
        except tk.TclError:
            pass
            
    def format_code(self):
        """Format selected text as code"""
        try:
            start, end = self.get_selected_text_range()
            selected_text = self.editor.get(start, end)
            if selected_text:
                if '\n' in selected_text:
                    # Multi-line code block
                    formatted_text = f"```\n{selected_text}\n```"
                else:
                    # Inline code
                    formatted_text = f"`{selected_text}`"
                self.editor.delete(start, end)
                self.editor.insert(start, formatted_text)
            else:
                self.editor.insert(tk.INSERT, "``")
                # Move cursor between backticks
                cursor_pos = self.editor.index(tk.INSERT)
                line, col = cursor_pos.split('.')
                new_pos = f"{line}.{int(col)-1}"
                self.editor.mark_set(tk.INSERT, new_pos)
        except tk.TclError:
            pass
            
    def format_heading(self, level):
        """Format line as heading"""
        cursor_pos = self.editor.index(tk.INSERT)
        line_start = f"{cursor_pos.split('.')[0]}.0"
        line_end = f"{cursor_pos.split('.')[0]}.end"
        
        line_content = self.editor.get(line_start, line_end)
        # Remove existing heading markers
        line_content = re.sub(r'^#+\s*', '', line_content)
        
        heading_markers = '#' * level
        formatted_line = f"{heading_markers} {line_content}"
        
        self.editor.delete(line_start, line_end)
        self.editor.insert(line_start, formatted_line)
        
    def format_bullet_list(self):
        """Format line as bullet list item"""
        cursor_pos = self.editor.index(tk.INSERT)
        line_start = f"{cursor_pos.split('.')[0]}.0"
        line_end = f"{cursor_pos.split('.')[0]}.end"
        
        line_content = self.editor.get(line_start, line_end)
        if not line_content.strip().startswith('-'):
            formatted_line = f"- {line_content.lstrip()}"
            self.editor.delete(line_start, line_end)
            self.editor.insert(line_start, formatted_line)
            
    def format_numbered_list(self):
        """Format line as numbered list item"""
        cursor_pos = self.editor.index(tk.INSERT)
        line_start = f"{cursor_pos.split('.')[0]}.0"
        line_end = f"{cursor_pos.split('.')[0]}.end"
        
        line_content = self.editor.get(line_start, line_end)
        if not re.match(r'^\d+\.', line_content.strip()):
            formatted_line = f"1. {line_content.lstrip()}"
            self.editor.delete(line_start, line_end)
            self.editor.insert(line_start, formatted_line)
            
    def format_link(self):
        """Insert or format link"""
        try:
            start, end = self.get_selected_text_range()
            selected_text = self.editor.get(start, end)
            
            # Create dialog for link
            link_window = tk.Toplevel(self.root)
            link_window.title("Insert Link")
            link_window.geometry("400x150")
            link_window.transient(self.root)
            link_window.grab_set()
            
            ttk.Label(link_window, text="Text:").grid(row=0, column=0, sticky='w', padx=5, pady=5)
            text_entry = ttk.Entry(link_window, width=40)
            text_entry.grid(row=0, column=1, padx=5, pady=5)
            text_entry.insert(0, selected_text)
            
            ttk.Label(link_window, text="URL:").grid(row=1, column=0, sticky='w', padx=5, pady=5)
            url_entry = ttk.Entry(link_window, width=40)
            url_entry.grid(row=1, column=1, padx=5, pady=5)
            
            def insert_link():
                text = text_entry.get()
                url = url_entry.get()
                if text and url:
                    link_text = f"[{text}]({url})"
                    if selected_text:
                        self.editor.delete(start, end)
                        self.editor.insert(start, link_text)
                    else:
                        self.editor.insert(tk.INSERT, link_text)
                    link_window.destroy()
                    
            ttk.Button(link_window, text="Insert", command=insert_link).grid(row=2, column=1, sticky='e', padx=5, pady=10)
            
            text_entry.focus()
            
        except tk.TclError:
            pass
            
    # Preview operations
    def toggle_preview(self):
        """Toggle preview pane"""
        if self.preview_visible:
            self.paned_window.remove(self.preview_frame)
            self.preview_visible = False
            self.update_status("Preview hidden")
        else:
            self.paned_window.add(self.preview_frame, weight=1)
            self.preview_visible = True
            self.update_preview()
            self.update_status("Preview shown")
            
    def update_preview(self):
        """Update preview content with proper styling"""
        if self.preview_visible:
            content = self.editor.get('1.0', tk.END + '-1c')
            try:
                self.preview.config(state='normal')
                self.preview.delete('1.0', tk.END)
                
                # Parse and render markdown with styling
                self.render_styled_markdown(content)
                
                self.preview.config(state='disabled')
            except Exception as e:
                self.preview.config(state='normal')
                self.preview.delete('1.0', tk.END)
                self.preview.insert('1.0', f"Preview error: {str(e)}")
                self.preview.config(state='disabled')
                
    def render_styled_markdown(self, content):
        """Render markdown content with proper styling in the preview"""
        lines = content.split('\n')
        current_pos = '1.0'
        in_code_block = False
        code_block_lang = ""
        
        for line in lines:
            line_start = current_pos
            
            # Handle code blocks
            if line.strip().startswith('```'):
                if not in_code_block:
                    in_code_block = True
                    code_block_lang = line.strip()[3:].strip()
                    continue
                else:
                    in_code_block = False
                    self.preview.insert(current_pos, '\n')
                    current_pos = self.preview.index(f"{current_pos} + 1 lines")
                    continue
                    
            if in_code_block:
                self.preview.insert(current_pos, line + '\n', 'code_block')
                current_pos = self.preview.index(f"{current_pos} + 1 lines")
                continue
            
            # Handle headings
            if line.startswith('#'):
                level = len(line) - len(line.lstrip('#'))
                if level <= 6:
                    heading_text = line.lstrip('#').strip()
                    tag = f"h{level}"
                    self.preview.insert(current_pos, heading_text + '\n\n', tag)
                    current_pos = self.preview.index(f"{current_pos} + 2 lines")
                    continue
            
            # Handle bullet lists
            if line.strip().startswith('- ') or line.strip().startswith('* '):
                bullet_text = '• ' + line.strip()[2:]
                self.preview.insert(current_pos, bullet_text + '\n', 'bullet')
                current_pos = self.preview.index(f"{current_pos} + 1 lines")
                continue
                
            # Handle numbered lists
            if re.match(r'^\s*\d+\.\s', line):
                self.preview.insert(current_pos, line + '\n', 'numbered')
                current_pos = self.preview.index(f"{current_pos} + 1 lines")
                continue
                
            # Handle blockquotes
            if line.strip().startswith('>'):
                quote_text = line.strip()[1:].strip()
                self.preview.insert(current_pos, quote_text + '\n', 'quote')
                current_pos = self.preview.index(f"{current_pos} + 1 lines")
                continue
            
            # Handle regular paragraphs with inline formatting
            if line.strip():
                self.render_inline_formatting(line, current_pos)
                self.preview.insert(self.preview.index(tk.INSERT), '\n\n', 'paragraph')
                current_pos = self.preview.index(f"{current_pos} + 2 lines")
            else:
                # Empty line
                self.preview.insert(current_pos, '\n')
                current_pos = self.preview.index(f"{current_pos} + 1 lines")
                
    def render_inline_formatting(self, text, start_pos):
        """Render inline formatting like bold, italic, code, links"""
        self.preview.mark_set(tk.INSERT, start_pos)
        
        i = 0
        while i < len(text):
            # Handle bold (**text**)
            if i < len(text) - 1 and text[i:i+2] == '**':
                end = text.find('**', i + 2)
                if end != -1:
                    bold_text = text[i+2:end]
                    self.preview.insert(tk.INSERT, bold_text, 'bold')
                    i = end + 2
                    continue
                    
            # Handle italic (*text*)
            if text[i] == '*':
                end = text.find('*', i + 1)
                if end != -1:
                    italic_text = text[i+1:end]
                    self.preview.insert(tk.INSERT, italic_text, 'italic')
                    i = end + 1
                    continue
                    
            # Handle inline code (`code`)
            if text[i] == '`':
                end = text.find('`', i + 1)
                if end != -1:
                    code_text = text[i+1:end]
                    self.preview.insert(tk.INSERT, code_text, 'code')
                    i = end + 1
                    continue
                    
            # Handle links ([text](url))
            if text[i] == '[':
                close_bracket = text.find(']', i)
                if close_bracket != -1 and close_bracket + 1 < len(text) and text[close_bracket + 1] == '(':
                    close_paren = text.find(')', close_bracket + 2)
                    if close_paren != -1:
                        link_text = text[i+1:close_bracket]
                        link_url = text[close_bracket+2:close_paren]
                        self.preview.insert(tk.INSERT, link_text, 'link')
                        i = close_paren + 1
                        continue
                        
            # Regular character
            self.preview.insert(tk.INSERT, text[i])
            i += 1
                
    def preview_in_browser(self):
        """Preview in web browser with enhanced styling"""
        content = self.editor.get('1.0', tk.END + '-1c')
        try:
            html = markdown.markdown(content, extensions=['codehilite', 'fenced_code', 'tables', 'toc'])
            
            # Create temporary HTML file with enhanced CSS
            with tempfile.NamedTemporaryFile(mode='w', suffix='.html', delete=False) as f:
                f.write(f"""
<!DOCTYPE html>
<html>
<head>
    <meta charset="utf-8">
    <title>Markdown Preview</title>
    <style>
        body {{
            font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, 'Helvetica Neue', Arial, sans-serif;
            max-width: 800px;
            margin: 0 auto;
            padding: 40px 20px;
            line-height: 1.6;
            color: #333;
            background-color: #fff;
        }}
        
        h1, h2, h3, h4, h5, h6 {{
            margin-top: 24px;
            margin-bottom: 16px;
            font-weight: 600;
            line-height: 1.25;
            color: #1f2328;
        }}
        
        h1 {{ font-size: 2em; border-bottom: 1px solid #d1d9e0; padding-bottom: 10px; }}
        h2 {{ font-size: 1.5em; border-bottom: 1px solid #d1d9e0; padding-bottom: 8px; }}
        h3 {{ font-size: 1.25em; }}
        h4 {{ font-size: 1em; }}
        h5 {{ font-size: 0.875em; }}
        h6 {{ font-size: 0.85em; color: #656d76; }}
        
        p {{ margin-bottom: 16px; }}
        
        code {{
            background-color: #f6f8fa;
            padding: 2px 6px;
            border-radius: 6px;
            font-family: 'SFMono-Regular', Consolas, 'Liberation Mono', Menlo, monospace;
            font-size: 85%;
            color: #d73a49;
        }}
        
        pre {{
            background-color: #f6f8fa;
            padding: 16px;
            border-radius: 6px;
            overflow-x: auto;
            font-family: 'SFMono-Regular', Consolas, 'Liberation Mono', Menlo, monospace;
            font-size: 85%;
            line-height: 1.45;
            border: 1px solid #d1d9e0;
        }}
        
        pre code {{
            background-color: transparent;
            padding: 0;
            border-radius: 0;
            color: #1f2328;
        }}
        
        blockquote {{
            border-left: 4px solid #d1d9e0;
            margin: 0;
            padding-left: 16px;
            color: #656d76;
            font-style: italic;
        }}
        
        ul, ol {{
            margin-bottom: 16px;
            padding-left: 32px;
        }}
        
        li {{
            margin-bottom: 4px;
        }}
        
        a {{
            color: #0969da;
            text-decoration: none;
        }}
        
        a:hover {{
            text-decoration: underline;
        }}
        
        table {{
            border-collapse: collapse;
            width: 100%;
            margin-bottom: 16px;
        }}
        
        th, td {{
            border: 1px solid #d1d9e0;
            padding: 8px 12px;
            text-align: left;
        }}
        
        th {{
            background-color: #f6f8fa;
            font-weight: 600;
        }}
        
        hr {{
            border: none;
            border-top: 1px solid #d1d9e0;
            margin: 24px 0;
        }}
        
        /* Blog-specific styling */
        .emoji {{
            font-size: 1.2em;
        }}
        
        /* Front matter styling */
        .front-matter {{
            background-color: #f6f8fa;
            border: 1px solid #d1d9e0;
            border-radius: 6px;
            padding: 16px;
            margin-bottom: 24px;
            font-family: 'SFMono-Regular', Consolas, 'Liberation Mono', Menlo, monospace;
            font-size: 14px;
        }}
    </style>
</head>
<body>
{html}
</body>
</html>
                """)
                temp_file = f.name
                
            webbrowser.open('file://' + temp_file)
            self.update_status("Opened preview in browser")
        except Exception as e:
            messagebox.showerror("Error", f"Could not create preview: {str(e)}")
            
    # Blog-specific operations
    def new_blog_post(self):
        """Create new blog post with template"""
        if self.check_unsaved_changes():
            today = datetime.now()
            date_str = today.strftime("%Y-%m-%d")
            time_str = today.strftime("%H:%M:%S")
            
            template = f"""---
layout: post
title: "Your Blog Post Title Here"
date: {date_str} {time_str} -0000
categories: [category1, category2, category3]
author: Unprepared Dev Team
---

# Your Blog Post Title Here

[Your engaging introduction here...]

## 🎯 What You'll Learn

- Key point 1
- Key point 2
- Key point 3

## Main Content Section

[Your main content here...]

### Example

```python
# Your code example here
def example_function():
    return "Hello, World!"
```

## 🎓 Key Takeaways

1. **Takeaway 1**: Explanation
2. **Takeaway 2**: Explanation
3. **Takeaway 3**: Explanation

---

*What questions do you have about this topic? Drop a comment below!*

**Happy coding! 🚀**
"""
            
            self.editor.delete('1.0', tk.END)
            self.editor.insert('1.0', template)
            self.current_file = None
            self.file_modified = True
            self.update_title()
            self.update_line_numbers()
            self.update_status("New blog post template created")
            
    def new_journal_entry(self):
        """Create new journal entry with template"""
        if self.check_unsaved_changes():
            today = datetime.now()
            date_str = today.strftime("%Y-%m-%d")
            time_str = today.strftime("%H:%M:%S")
            day_name = today.strftime("%A")
            
            template = f"""---
layout: post
title: "{date_str} - {day_name} Journal Entry"
date: {date_str} {time_str} -0000
categories: [journal, daily-life, personal]
author: Unprepared Dev Team
---

# {day_name}, {today.strftime("%B %d, %Y")} - [What Made Today Interesting]

[How are you feeling today? What's on your mind?]

## 🌅 How the Day Started

[What did your morning look like?]

## 💻 Code & Work Updates

[What did you work on today?]

### What I Built/Fixed/Learned:
- **Project/Task 1**: 
- **Project/Task 2**: 

### Challenges I Faced:
- **Challenge 1**: 

## 🧠 Thoughts & Reflections

[What's been on your mind?]

## 📚 What I'm Learning

- **Currently Reading/Watching**: 
- **Key Takeaway**: 

## 🎯 Goals & Progress

### Today's Wins:
- [ ] 
- [ ] 

### Tomorrow's Focus:
- [ ] 
- [ ] 

## 🌟 Random Thoughts & Observations

[Space for whatever else is on your mind]

---

*[End with a thought or something you're looking forward to]*

**[Your sign-off]**
"""
            
            self.editor.delete('1.0', tk.END)
            self.editor.insert('1.0', template)
            self.current_file = None
            self.file_modified = True
            self.update_title()
            self.update_line_numbers()
            self.update_status("New journal entry template created")
            
    def insert_date(self):
        """Insert current date at cursor"""
        today = datetime.now().strftime("%Y-%m-%d")
        self.editor.insert(tk.INSERT, today)

def main():
    """Main function to run the application"""
    root = tk.Tk()
    app = MarkdownEditor(root)
    root.mainloop()

if __name__ == "__main__":
    main()