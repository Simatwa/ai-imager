# AI-Imager

## Overview
A Flask-based web application for generating and manipulating images using AI models — specifically OpenAI's DALL-E and Bing Image Creator.

## Features
- Generate images from text prompts (DALL-E)
- Edit images using masks
- Create image variations
- Generate images with Bing Image Creator
- History tracking per user session

## Architecture
- **Backend**: Python + Flask
- **AI**: OpenAI DALL-E API (`openai==0.27.4`), Bing Image Creator
- **Image Processing**: Pillow
- **Templates**: Jinja2 HTML templates in `contents/templates/`
- **Static Assets**: CSS, JS, fonts in `contents/static/`

## Project Structure
```
ai_imager/        - Main Python package
  __init__.py     - Package init, data directory setup
  __main__.py     - Entry point
  web_interface.py - Flask routes and API
  imager.py       - OpenAI/Bing image generation logic
  bing.py         - Bing Image Creator integration
  common.py       - History and utilities
contents/         - Web assets (templates, static files, uploads)
run.py            - Replit startup script (port 5000, host 0.0.0.0)
requirements.txt  - Python dependencies
```

## Running
The app starts via `python run.py` on port 5000 with host `0.0.0.0`.

## Environment Variables
- `OPENAI_API_KEY` - Required for DALL-E image generation

## Dependencies
- Flask >= 2.3.0
- openai == 0.27.4
- Pillow
- appdirs
- BingImageCreator == 0.1.2.1
- aiohttp, regex, requests
