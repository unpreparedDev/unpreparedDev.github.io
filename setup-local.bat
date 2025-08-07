@echo off
echo Installing Jekyll and dependencies...
echo.

echo Step 1: Installing Bundler...
gem install bundler
echo.

echo Step 2: Installing project dependencies...
bundle install
echo.

echo Step 3: Building the site...
bundle exec jekyll build
echo.

echo Setup complete! You can now run:
echo   bundle exec jekyll serve
echo.
echo Then open http://localhost:4000 in your browser
echo.
pause