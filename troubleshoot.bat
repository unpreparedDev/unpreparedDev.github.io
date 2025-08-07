@echo off
echo Troubleshooting Jekyll setup...
echo.

echo Checking Ruby installation...
ruby --version
echo.

echo Checking Bundler installation...
bundler --version
echo.

echo Checking Jekyll installation...
jekyll --version
echo.

echo Checking if Gemfile.lock exists...
if exist Gemfile.lock (
    echo Gemfile.lock found - dependencies should be installed
) else (
    echo Gemfile.lock not found - run: bundle install
)
echo.

echo Current directory contents:
dir
echo.

echo If you see errors above, try:
echo 1. gem install bundler
echo 2. bundle install
echo 3. bundle exec jekyll serve
echo.
pause