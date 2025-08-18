# Markdown Editor - Word-like Editor for Blog Posts

A desktop markdown editor specifically designed for writing and editing blog posts with a Word-like interface. Perfect for editing your Unprepared Developer blog posts!

## Features

### ✨ Core Features
- **Word-like Interface**: Familiar toolbar and menu system
- **Live Preview**: Side-by-side markdown and rendered preview
- **Syntax Highlighting**: Visual feedback for markdown syntax
- **Line Numbers**: Easy navigation and reference
- **Auto-save Prompts**: Never lose your work

### 📝 Editing Features
- **Rich Formatting Toolbar**: Bold, italic, code, headings, lists, links
- **Keyboard Shortcuts**: Standard shortcuts for all common operations
- **Find & Replace**: Quick text searching
- **Undo/Redo**: Full edit history
- **Smart Formatting**: Automatic markdown syntax insertion

### 📱 Blog-Specific Features
- **Blog Post Templates**: Pre-formatted templates for technical posts
- **Journal Entry Templates**: Templates for personal/daily journal posts
- **Date Insertion**: Quick current date insertion
- **Front Matter Support**: YAML front matter for Jekyll blogs

### 🔍 Preview Options
- **Side-by-side Preview**: Live rendered preview as you type
- **Browser Preview**: Open full preview in your web browser
- **Toggle Preview**: Show/hide preview pane

## Installation

### Prerequisites
- Python 3.7 or higher
- tkinter (usually comes with Python)

### Setup
1. **Clone or download** the markdown editor files
2. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```
3. **Run the editor**:
   ```bash
   python markdown_editor.py
   ```

### Alternative Installation (Standalone)
If you just want the editor file:
1. Download `markdown_editor.py`
2. Install markdown: `pip install markdown`
3. Run: `python markdown_editor.py`

## Usage

### Getting Started
1. **Launch** the editor: `python markdown_editor.py`
2. **Create new file**: Ctrl+N or File → New
3. **Open existing file**: Ctrl+O or File → Open
4. **Start writing** your markdown content

### Blog Post Creation
1. **New Blog Post**: Blog → New Blog Post
   - Creates a template with proper front matter
   - Includes common sections and formatting
   - Pre-filled with current date

2. **New Journal Entry**: Blog → New Journal Entry
   - Personal journal template
   - Daily reflection sections
   - Goal tracking areas

### Formatting Text
- **Bold**: Ctrl+B or click B button
- **Italic**: Ctrl+I or click I button  
- **Code**: Ctrl+` or click Code button
- **Headings**: H1, H2, H3 buttons or Format menu
- **Lists**: Bullet/numbered list buttons
- **Links**: Ctrl+K or Link button

### Preview Options
- **Toggle Preview**: F5 or View → Toggle Preview
- **Browser Preview**: Ctrl+F5 or View → Preview in Browser
- **Live Updates**: Preview updates automatically as you type

## Keyboard Shortcuts

### File Operations
- `Ctrl+N` - New file
- `Ctrl+O` - Open file
- `Ctrl+S` - Save file
- `Ctrl+Shift+S` - Save as

### Edit Operations
- `Ctrl+Z` - Undo
- `Ctrl+Y` - Redo
- `Ctrl+X` - Cut
- `Ctrl+C` - Copy
- `Ctrl+V` - Paste
- `Ctrl+F` - Find text

### Formatting
- `Ctrl+B` - Bold
- `Ctrl+I` - Italic
- `Ctrl+`` - Code formatting
- `Ctrl+K` - Insert link

### View
- `F5` - Toggle preview pane
- `Ctrl+F5` - Preview in browser

## File Structure

```
markdown_editor.py          # Main application file
requirements.txt            # Python dependencies
README_markdown_editor.md   # This documentation
```

## Supported File Types

- **Markdown files** (`.md`) - Primary format
- **Text files** (`.txt`) - Plain text editing
- **All files** (`*.*`) - Any text-based file

## Blog Integration

### Front Matter Support
The editor supports Jekyll-style front matter:
```yaml
---
layout: post
title: "Your Post Title"
date: 2024-01-15 10:00:00 -0000
categories: [category1, category2]
author: Your Name
---
```

### Template Categories
- **Technical Posts**: algorithms, interview-prep, system-design
- **Career Posts**: career, job-search, professional-development
- **Personal Posts**: journal, daily-life, reflections

## Tips & Best Practices

### Writing Tips
1. **Use the preview** to see how your post will look
2. **Save frequently** - Ctrl+S becomes second nature
3. **Use templates** for consistent formatting
4. **Preview in browser** for final check before publishing

### Workflow Suggestions
1. **Start with template** - Blog → New Blog Post
2. **Write in sections** - Use headings to organize
3. **Add code examples** - Use the Code button for formatting
4. **Preview regularly** - Toggle preview pane (F5)
5. **Save to _posts folder** - Direct integration with Jekyll

## Troubleshooting

### Common Issues

**Editor won't start**
- Check Python version: `python --version`
- Install requirements: `pip install -r requirements.txt`
- Try: `python -m tkinter` to test tkinter

**Preview not working**
- Install markdown: `pip install markdown`
- Check console for error messages

**Formatting buttons not working**
- Make sure text is selected for formatting
- Try keyboard shortcuts as alternative

**File won't save**
- Check file permissions
- Make sure directory exists
- Try "Save As" instead

### Performance Tips
- **Large files**: Preview updates may be slow with very large files
- **Memory**: Close preview pane if editing very large documents
- **Startup**: First launch may be slow while loading dependencies

## Extending the Editor

The editor is designed to be easily customizable:

### Adding New Templates
Edit the `new_blog_post()` or `new_journal_entry()` methods to customize templates.

### Adding Shortcuts
Add new key bindings in the `bind_events()` method.

### Customizing Appearance
Modify the `setup_styles()` method to change fonts, colors, and layout.

## License

Free to use and modify for personal and commercial projects.

## Support

For issues or feature requests:
1. Check this README for solutions
2. Review the code comments for understanding
3. Test with a simple markdown file first

---

**Happy writing! 📝**

*Perfect for crafting your next Unprepared Developer blog post!*