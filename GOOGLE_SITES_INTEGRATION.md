# 🛠️ Integration Playbook: Model A (Full Hub Embed in Google Sites)

This step-by-step guide explains how to deploy your **Time Value of Money (TVM) Workshop Showcase** to GitHub Pages and embed the entire interactive hub seamlessly into your Google Sites portfolio.

---

## 🧭 Overview of the Flow

```mermaid
graph LR
    A[Local Folder] -->|Push Code| B[GitHub Repository]
    B -->|Enable Pages| C[GitHub Pages URL]
    C -->|Embed Link| D[Google Sites Page]
    D -->|Publish| E[Live Portfolio Showcase]
```

---

## 📋 Step 1: Initialize and Push to GitHub

You need to put your folder on GitHub first so that it can be hosted publicly.

1. **Create a GitHub Account** (if you don't have one) at [github.com](https://github.com).
2. **Create a New Repository**:
   * Click **New** (or the `+` icon in the top-right corner) and select **New repository**.
   * Set **Repository name** to `tvm-workshop-activity`.
   * Set the visibility to **Public** (required for free GitHub Pages hosting).
   * Leave "Add a README", ".gitignore", and "Choose a license" **unchecked** (we already have custom files for these).
   * Click **Create repository**.
3. **Upload Your Workspace Files**:
   * **Option 1 (Easiest - Drag & Drop)**: On your new repository page, click the link that says **"uploading an existing file"**. Drag all the files from your local `tvm workshop activity` folder and drop them into the browser. Click **Commit changes**.
   * **Option 2 (Professional - Git CLI)**: Open terminal in your local folder and run:
     ```bash
     git init
     git add .
     git commit -m "Initialize TVM EdTech Showcase"
     git branch -M main
     git remote add origin https://github.com/YOUR_USERNAME/tvm-workshop-activity.git
     git push -u origin main
     ```

---

## 🚀 Step 2: Enable GitHub Pages

Once your files are pushed, turn on GitHub Pages to host your interactive showcase live.

1. In your GitHub repository, click on the **Settings** tab (the gear icon on the top horizontal menu).
2. In the left-hand sidebar, click on **Pages** (under the "Code and automation" category).
3. Under **Build and deployment**:
   * Set **Source** to `Deploy from a branch`.
   * Under **Branch**, change `None` to `main` (or `master`).
   * Leave the folder selector set to `/ (root)`.
   * Click the **Save** button.
4. **Retrieve Your Live URL**:
   * Wait 1–2 minutes for GitHub Actions to build the site.
   * Refresh the page. At the top of the **Pages** screen, you will see a box that says:
     > 🟢 **Your site is live at** `https://YOUR_USERNAME.github.io/tvm-workshop-activity/`
   * **Copy this URL.** This link loads your new master `index.html` hub.

---

## 🎨 Step 3: Embed in Google Sites

Now, embed your live, interactive portfolio piece directly into your Google Site.

1. Open your portfolio in the **Google Sites Editor**.
2. Navigate to the page where you want to show your automation projects, or create a brand-new page named **"AI & EdTech Showcase"**.
3. **Insert the Embed Element**:
   * On the right-hand panel, select the **Insert** tab and click **Embed** (or double-click anywhere on the canvas grid and click the yellow **`< >` Embed** circle icon).
4. **Configure the Embed**:
   * In the "Embed from the web" popup, select **By URL**.
   * Paste your copied GitHub Pages link: `https://YOUR_USERNAME.github.io/tvm-workshop-activity/`
   * Google Sites will fetch a preview. Select **Whole page** (not just a preview card) to display the live application.
   * Click **Insert**.
5. **Adjust Showcase Layout Dimensions (Critical)**:
   * **Width**: Click and drag the blue circle anchors on the left and right sides of the embedded widget to stretch it to the **full width** of your page grid.
   * **Height**: Drag the bottom blue circle anchor downwards until the container height is roughly **850px to 900px**. 
     > [!TIP]
     > Setting the height to ~900px guarantees that the left sidebar navigation, worksheet cards, and the interactive Chart.js graphs render fully without triggering an ugly second inner scrollbar on desktop viewports.

---

## 🔄 Step 4: Test & Publish

1. Click the **Preview** button (computer/phone icon on the top Google Sites menu bar) to test the showcase.
2. Verify that clicking on **Live Calculator**, **Student Worksheet**, **Workshop Flyer**, and **Behind the Scenes** tabs works instantly inside the embed.
3. If everything looks pixel-perfect, close the preview and hit **Publish** in the top-right corner of Google Sites!

---

## 💡 Maintenance Tip
Whenever you want to modify calculations, styles, or add text, **only edit the code in your GitHub repository**. Any commit you push to GitHub will deploy to your Pages URL and update your Google Site **automatically**! You never have to touch Google Sites to edit this project again.
