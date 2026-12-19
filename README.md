# virzon-tools
Official Android Utility Toolkit by Virzon — built with Python and Flet.

# VIRZON TOOLS

**Android Utility Toolkit by Virzon**

- Product: Virzon Tools
- Version: 0.3.0
- Framework: Python + Flet
- Distribution: Android APK
- Repository: Private

## Project status

This repository is the new development home for Virzon Tools. The initial
application foundation includes a dashboard, category navigation, Settings,
and About pages. The category cards are currently module entry points;
individual utilities will be implemented in subsequent development stages.

## Build APK with GitHub Actions

1. Create a **Private** GitHub repository named `virzon-tools`.
2. Upload the project files while preserving the folder structure.
3. Open the repository's **Actions** tab.
4. Select **Build Virzon Tools APK**.
5. Run the workflow with **Run workflow**, or push a commit to `main`.
6. Open the completed workflow run and download the APK from **Artifacts**.

## Development principles

- Keep personal credentials, Telegram sessions, and private vault data out
  of this repository.
- Do not commit API keys, passwords, tokens, or private user data.
- Build and test each module before treating it as a completed feature.
- Keep Virzon Uploader as a separate product.
