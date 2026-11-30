# Indonesia Trending Topics Tracker

Fetches Google Trends' trending searches for Indonesia every 3 hours using GitHub Actions (free)
and saves them in `data/latest.csv` and `data/history.csv`.

## Setup
1. Create a new GitHub repository (public repos get unlimited Actions minutes; private get 2,000 free min/month).
2. Upload all files from this folder, keeping the `.github/workflows/` path.
3. Go to Settings > Actions > General > Workflow permissions and choose "Read and write permissions".
4. Go to the Actions tab, open "Fetch Indonesia trends", and click "Run workflow" to test it.
5. After it runs, open `data/latest.csv` in your repo.
