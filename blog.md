---
layout: page
title: Blog
permalink: /blog/
---

# All Blog Posts

Welcome to my blog archive! Here you'll find all my posts organized chronologically. Use the categories and tags to find content that interests you most.

<div class="blog-index">
  {%- if site.posts.size > 0 -%}
    <ul class="post-list">
      {%- for post in site.posts -%}
      <li class="post-item">
        {%- assign date_format = site.date_format | default: "%b %-d, %Y" -%}
        <span class="post-meta">{{ post.date | date: date_format }}</span>
        <h3 class="post-title">
          <a class="post-link" href="{{ post.url | relative_url }}">
            {{ post.title | escape }}
          </a>
        </h3>
        {%- if post.excerpt -%}
          <div class="post-excerpt">
            {{ post.excerpt | strip_html | truncatewords: 30 }}
          </div>
        {%- endif -%}
        {%- if post.categories.size > 0 -%}
          <div class="post-categories">
            {%- for category in post.categories -%}
              <span class="category-tag">{{ category }}</span>
            {%- endfor -%}
          </div>
        {%- endif -%}
      </li>
      {%- endfor -%}
    </ul>
  {%- else -%}
    <p>No posts yet. Check back soon!</p>
  {%- endif -%}
</div>