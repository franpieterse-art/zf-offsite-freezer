# PROJECT FREEZER V7

Static installable web app based on V6. No server or database required.

1. Extract this ZIP. Create a private GitHub repository and upload the contents (public folder, render.yaml, README.md).
2. In Render select New > Static Site and connect the repository. Branch: main. Build command: `echo "Static app ready"`. Publish directory: `public`. Deploy. Alternatively use the render.yaml Blueprint.
3. Open the Render URL in Chrome or Edge. Click IMPORT STOCK and select the latest WH Location Inventory .xlsx. Confirm replacement.
4. Click a rack, use SEARCH & SHOW, click any matching location across the freezer.
5. Install via browser menu if desired.

Privacy: no real stock is embedded in this deployment package. Excel is parsed locally; stock is stored in the current browser only. A private GitHub repository does not make a Render static site private. No authentication or shared database is included. Do not publish inventory in the repository. Import separately on each device. Offline app shell is cached after first successful online load. Browser storage may be cleared.

Local test: `python -m http.server 8000 --directory public` then open http://localhost:8000.
