source "https://rubygems.org"

# For building the site locally: `bundle exec jekyll serve`.
# The deploy workflow builds with GitHub Pages' own gems and does not read this file. The exact versions below are
# the ones GitHub Pages uses (https://pages.github.com/versions/), so a local build gives the same pages. The
# `github-pages` gem is left out because it also installs many gems the site does not use, with their security alerts.
gem "jekyll", "3.10.0"
gem "kramdown", "2.4.0"
gem "kramdown-parser-gfm", "1.1.0"
gem "liquid", "4.0.4"
gem "rouge", "3.30.0"

group :jekyll_plugins do
  gem "jekyll-feed", "0.17.0"
  gem "jekyll-seo-tag", "2.8.0"
  gem "jekyll-sitemap", "1.4.0"
  gem "jekyll-relative-links", "0.6.1"
  gem "jekyll-titles-from-headings", "0.5.3"
end
