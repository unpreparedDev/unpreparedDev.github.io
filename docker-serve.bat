@echo off
echo Starting Jekyll with Docker...
echo.
echo Your blog will be available at: http://localhost:4000
echo Press Ctrl+C to stop the server
echo.
docker run --rm -it --volume="%cd%:/srv/jekyll" --publish 4000:4000 jekyll/jekyll:latest jekyll serve --watch --drafts --unpublished