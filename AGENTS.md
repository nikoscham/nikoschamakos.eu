## Development

This is a Jekyll 3.10 site with no theme: its layouts are in `_layouts/`, `_includes/`, and its styles in
`assets/css/style.css`. Gem versions in `Gemfile` match GitHub Pages
(https://pages.github.com/versions/); keep them in step with it.

Start the dev server in the background, with drafts (`--future` because their dates are in the future):

```
bundle exec jekyll serve --drafts --future
```

It serves at http://localhost:4000. Restart it after editing `_config.yml`.

## Documentation

- Jekyll: https://jekyllrb.com/docs/
