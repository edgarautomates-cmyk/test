# Co-Build Lead Generation - Setup Instructions

This guide walks you through setting up the automated lead generation workflow in n8n Cloud.

## 📋 Prerequisites

Before starting, make sure you have:
- ✅ n8n Cloud account (sign up at https://n8n.io if you don't have one)
- ✅ Firecrawl API key: `fc-31c433784440482697eb9bf663566f99`
- ✅ Google account for Sheets and Gmail
- ✅ Access to info@buildwithstep.com email

## 🚀 Setup Steps

### Step 1: Access Your n8n Cloud Instance

1. Go to https://app.n8n.cloud
2. Log in with your credentials
3. You should see your n8n dashboard

### Step 2: Set Up Google Sheets Credentials

The workflow needs access to create and write to Google Sheets.

1. **In n8n dashboard**, click on your profile icon (top right)
2. Select **"Credentials"**
3. Click **"+ New Credential"**
4. Search for **"Google Sheets OAuth2 API"**
5. Click on it and follow these steps:
   - Click **"Connect my account"**
   - Sign in with your Google account
   - Grant n8n permissions to:
     - Create spreadsheets
     - Read and write to spreadsheets
   - Once connected, name it **"Google Sheets account"**
   - Click **"Save"**

### Step 3: Set Up Gmail Credentials

The workflow needs to send email notifications.

1. Still in **"Credentials"** section
2. Click **"+ New Credential"**
3. Search for **"Gmail OAuth2"**
4. Click on it and follow these steps:
   - Click **"Connect my account"**
   - Sign in with your Google account (use the one that can send from info@buildwithstep.com or has access to it)
   - Grant n8n permissions to send emails
   - Name it **"Gmail account"**
   - Click **"Save"**

**Important Note about Gmail:**
- If info@buildwithstep.com is a Google Workspace email, sign in with that account
- If it's an alias or forwarding address, you may need to set it up separately in Gmail settings

### Step 4: Import the Workflow

1. In n8n dashboard, click **"Workflows"** in the left sidebar
2. Click **"+ New Workflow"** (or "Import from File")
3. **Option A - Import from File:**
   - Click the **"⋮"** menu (three dots) in top right
   - Select **"Import from File"**
   - Upload the file: `workflows/cobuild_lead_generation.json`
4. **Option B - Manual Setup:**
   - Copy the entire contents of `workflows/cobuild_lead_generation.json`
   - In n8n, press `Ctrl+V` (or `Cmd+V` on Mac) to paste

### Step 5: Connect Credentials to Nodes

After importing, you need to link your credentials to the workflow nodes:

1. **Google Sheets Node** ("Create Google Sheet"):
   - Click on the node
   - In the right panel, find **"Credential to connect with"**
   - Select **"Google Sheets account"** (the one you created in Step 2)

2. **Google Sheets Node** ("Write Leads to Sheet"):
   - Click on the node
   - Select the same **"Google Sheets account"** credential

3. **Gmail Node** ("Send Email Notification"):
   - Click on the node
   - Find **"Credential to connect with"**
   - Select **"Gmail account"** (the one you created in Step 3)

### Step 6: Verify the Schedule

1. Click on the **"Every Sunday 8PM"** node (first node in the workflow)
2. Verify the schedule settings:
   - **Trigger Interval:** Cron
   - **Cron Expression:** `0 20 * * 0`
   - **Timezone:** Europe/Riga
3. This means: "Run at 20:00 (8PM) on Sunday (day 0) every week"

### Step 7: Test the Workflow (IMPORTANT!)

Before enabling the automatic schedule, test it manually:

1. **Save the workflow** (top right corner - "Save" button)
2. Click **"Execute Workflow"** (play button at bottom)
3. Watch the execution:
   - ✅ Instagram scraping should run
   - ✅ LinkedIn scraping should run
   - ✅ Leads should merge
   - ✅ Google Sheet should be created
   - ✅ Leads should be written to sheet
   - ✅ Email notification should be sent

**Expected Results:**
- A new Google Sheet named "Co-Build Leads - [Today's Date]" in your Google Drive
- An email sent to info@buildwithstep.com with summary
- Workflow shows all green checkmarks ✅

**If something fails:**
- Check the error message in the failed node
- Verify credentials are connected correctly
- See "Troubleshooting" section below

### Step 8: Activate the Workflow

Once the test succeeds:

1. Toggle the **"Active"** switch at the top of the workflow (should turn blue/green)
2. The workflow will now run automatically every Sunday at 8:00 PM Riga time

## 🎯 What Happens After Activation

**Every Sunday at 8:00 PM (Riga/EET timezone):**
1. Workflow automatically starts
2. Scrapes Instagram for leads (target: 25)
3. Scrapes LinkedIn for leads (target: 25)
4. Filters for coaches, consultants, agencies in Riga/Latvia
5. Creates a new Google Sheet with all data
6. Sends email notification to info@buildwithstep.com

## 🔧 Configuration Options

### Adjust Number of Leads

To change from 50 leads to a different number:

1. Click on **"Scrape Instagram"** node
2. In the code, find the line: `if (instagramLeads.length >= 25) break;`
3. Change `25` to your desired number (e.g., `15` for 15 Instagram leads)
4. Repeat for **"Scrape LinkedIn"** node

### Change Schedule

To run on a different day/time:

1. Click on **"Every Sunday 8PM"** node
2. Modify the cron expression:
   - Every day at 9AM: `0 9 * * *`
   - Every Monday at 6PM: `0 18 * * 1`
   - Twice a week (Mon & Thu at 8PM): Use two separate schedule triggers

### Change Notification Email

1. Click on **"Send Email Notification"** node
2. Change the **"Send To"** field to your desired email address

## 🐛 Troubleshooting

### Issue: "Authentication failed" on Google Sheets

**Solution:**
- Go to Credentials > Google Sheets account
- Click "Reconnect"
- Re-authenticate with your Google account

### Issue: "Firecrawl API rate limit exceeded"

**Cause:** You've used up your 900 Firecrawl credits

**Solution:**
- Check your Firecrawl account at https://firecrawl.dev
- Either wait for credit reset or upgrade your plan
- **Recommended:** Migrate to Apify (see "Next Steps" below)

### Issue: Gmail node fails with "permission denied"

**Solution:**
- Verify the Gmail account you connected has access to send from info@buildwithstep.com
- If not, either:
  - Option A: Add that email as an alias in Gmail settings
  - Option B: Use a different sender email and forward/filter

### Issue: No leads found (0 results)

**Possible causes:**
- Target profiles are private (Instagram/LinkedIn)
- Search keywords too specific
- Firecrawl having issues accessing social media

**Solution:**
- Check Firecrawl dashboard for scraping errors
- Try adjusting keywords in the Code nodes
- Consider alternative scraping methods (see "Next Steps")

### Issue: Workflow times out

**Cause:** Scraping takes too long (>5 minutes)

**Solution:**
- Reduce the number of leads per run
- Add better error handling to skip failed profiles faster

## 📊 Monitoring Your Workflow

### View Execution History

1. Go to **"Executions"** in the left sidebar
2. You'll see all past runs with:
   - ✅ Success (green)
   - ❌ Error (red)
   - ⏸️ Running (blue)
3. Click on any execution to see details

### Check Your Leads

All leads are stored in Google Sheets in your Google Drive. Each run creates a new sheet:
- "Co-Build Leads - 2024-02-09"
- "Co-Build Leads - 2024-02-16"
- etc.

## 🔄 Next Steps

### Migrate to Apify (Recommended for Week 2)

Your current Firecrawl credits (900) will only last 1-2 runs. To make this sustainable:

1. **Sign up for Apify** (free tier: $5/month credits)
   - Go to https://apify.com
   - Create account
   - Get your API token

2. **Update the workflow**
   - Replace Firecrawl nodes with Apify actors
   - Apify has dedicated Instagram and LinkedIn scrapers
   - Much more cost-effective for weekly automation

3. **Request help**
   - Ask me to rebuild the workflow with Apify once you have your API token

### Enhance Lead Quality

Future improvements to consider:
- **Email enrichment**: Use Hunter.io to find contact emails
- **Lead scoring**: Rank leads by follower count + tool mentions
- **Duplicate detection**: Avoid scraping same profiles multiple times
- **Engagement metrics**: Track likes/comments as quality indicators

## 📞 Need Help?

If you encounter issues:

1. **Check execution logs** in n8n (see "Monitoring" section)
2. **Review error messages** - they usually point to the problem
3. **Test nodes individually** - Execute single nodes to isolate issues
4. **Share the error** - Send me the error message and I'll help debug

## ✅ Success Checklist

Before considering setup complete, verify:

- [ ] n8n workflow imported successfully
- [ ] Google Sheets credential connected and working
- [ ] Gmail credential connected and working
- [ ] Test execution completed successfully
- [ ] Received test email at info@buildwithstep.com
- [ ] Found test Google Sheet in Google Drive with data
- [ ] Workflow is activated (toggle switch ON)
- [ ] Schedule is set to Sunday 8PM Riga time

## 🎉 You're Done!

Your automated lead generation system is now live! Every Sunday at 8PM, you'll receive fresh leads delivered straight to your inbox.

**Current Limitations:**
- Firecrawl credits limited (migrate to Apify next week)
- No automated outreach (just lead collection)
- Basic filtering (can be enhanced)

**What You're Getting:**
- 50 qualified leads per week
- Coaches, consultants, agencies in Riga/Latvia
- Contact info + business intelligence
- Zero manual work after setup

---

**Last Updated:** 2024-02-09
**Version:** 1.0 (Firecrawl)
**Next Version:** 2.0 (Apify migration planned)
