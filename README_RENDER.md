# Deploy COT Terminal on Render

## Files Render needs

- `cot_refresh_server.py`
- `index.html`
- `app.js`
- `styles.css`
- `🌞Futures.txt`
- `requirements.txt`
- `render.yaml`

## Option 1: Manual Render web service

1. Put this folder in a GitHub repository.
2. In Render, choose **New +** > **Web Service**.
3. Connect the GitHub repository.
4. Use these settings:
   - Runtime: `Python`
   - Build command: `pip install -r requirements.txt`
   - Start command: `python cot_refresh_server.py`
   - Instance type: `Free`
5. Deploy.

Render will set the `PORT` automatically. The server will listen on that port.

## Option 2: Render Blueprint

1. Put this folder in a GitHub repository.
2. In Render, choose **New +** > **Blueprint**.
3. Select the repository.
4. Render will read `render.yaml` and create the web service.

## After deployment

- Open the Render URL.
- Press **REFRESH** to download the latest CFTC files and recalculate the tables.
- Free Render services can sleep when inactive, so the first page load may take a little longer.
