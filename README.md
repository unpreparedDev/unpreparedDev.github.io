# My GitHub Pages Blog

A modern, responsive blog built with Jekyll and hosted on GitHub Pages.

## Features

- **Modern Design**: Clean, professional layout with responsive design
- **Markdown Support**: Write posts in Markdown for easy formatting
- **SEO Optimized**: Built-in SEO tags and sitemap generation
- **Fast Loading**: Optimized CSS and minimal JavaScript
- **Mobile Friendly**: Responsive design works on all devices

## Getting Started

### Prerequisites

- Ruby 2.7 or higher
- Bundler gem

### Local Development

1. Clone this repository:
   ```bash
   git clone https://github.com/yourusername/yourusername.github.io.git
   cd yourusername.github.io
   ```

2. Install dependencies:
   ```bash
   bundle install
   ```

3. Run the development server:
   ```bash
   bundle exec jekyll serve
   ```

4. Open your browser to `http://localhost:4000`

### Writing Posts

1. Create a new file in the `_posts` directory
2. Name it using the format: `YYYY-MM-DD-title.md`
3. Add front matter at the top:
   ```yaml
   ---
   layout: post
   title: "Your Post Title"
   date: 2024-01-25 10:00:00 -0000
   categories: [category1, category2]
   author: Your Name
   ---
   ```
4. Write your content in Markdown below the front matter

### Customization

- Edit `_config.yml` to update site settings
- Modify styles in `_sass/` directory
- Update layouts in `_layouts/` directory
- Add reusable components in `_includes/` directory

## Deployment

This site is automatically deployed to GitHub Pages when you push to the main branch. Your site will be available at `https://yourusername.github.io`.

## File Structure

```
├── _config.yml          # Site configuration
├── _layouts/            # HTML templates
│   ├── default.html     # Base layout
│   ├── home.html        # Homepage layout
│   ├── post.html        # Blog post layout
│   └── page.html        # Static page layout
├── _includes/           # Reusable components
│   ├── head.html        # HTML head section
│   ├── header.html      # Site header
│   ├── footer.html      # Site footer
│   └── social.html      # Social media links
├── _sass/               # Sass stylesheets
│   ├── _variables.scss  # Style variables
│   ├── _base.scss       # Base styles
│   └── _layout.scss     # Layout styles
├── _posts/              # Blog posts
├── assets/              # Static assets
│   └── css/
│       └── style.scss   # Main stylesheet
├── index.md             # Homepage
├── blog.md              # Blog index page
├── about.md             # About page
└── Gemfile              # Ruby dependencies
```

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test locally
5. Submit a pull request

## License

This project is open source and available under the [MIT License](LICENSE).

## Support

If you have questions or need help, please open an issue in this repository.