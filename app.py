"""
SAMPLE PLAYWRIGHT AUTOMATION SCRIPT
- Logs into a website
- Visits multiple internal URLs
- Clicks a button
- Fills a form
- Submits the form
"""

import asyncio
from playwright.async_api import async_playwright


# =========================
# CONFIGURATION SECTION
# =========================

# Login credentials and URLs
LOGIN_URL = "https://mahasagar.in/login"
EMAIL = "abhijeetsahoo2452004@gmail.com"
PASSWORD = "12345678"


# Internal URLs
url_1 = "https://mahasagar.in/admin/projects"
url_2 = "https://mahasagar.in/admin/pillars"
url_3 = "https://mahasagar.in/admin/keyword-report"
url_4 = "https://mahasagar.in/admin/outlines"
url_5 = "https://mahasagar.in/admin/blog"


# Login form selectors
EMAIL_INPUT_SELECTOR = "#email"      # or input[name="email"]
PASSWORD_INPUT_SELECTOR = "#password"      # or input[name="password"]
LOGIN_BUTTON_SELECTOR   = 'button[type="submit"]'       # or button[type="submit"]

# add buttons selectors
ADD_PROJECT_BTN = "https://mahasagar.in/admin/projects/create" # button to open form
ADD_KEYWORD_REPORT_BTN = "https://mahasagar.in/admin/keyword-report/create" # button to open form
ADD_OUTLINE_BTN = "https://mahasagar.in/admin/outlines/create" # button to open form
ADD_BLOG_BTN = "https://mahasagar.in/admin/blog/create" # button to open form


# Form field selectors add project
FORM_FIELDS_ADD_PROJECT = {
    "#name": "testing_project_automation",
    "#description": "this is description",
}

# Form field selectors add pillars
FORM_FIELDS_ADD_CATEGORY = {
    # "#project_id": "testing_project_automation",
    "#category_name": "testing_pillars_automation_create_category12",
    # "#title": "testing_pillars_automation_creating_title",
}
ADD_CATEGORY_BUTTON = '#btnAddCategory'
SAVE_CATEGORY_BUTTON = '#btnSaveCategory'
FORM_FIELDS_ADD_TITLE = {
    # "#project_id": "testing_project_automation",
    # "#category_id_input": "testing_pillars_automation_create_category",
    "#title": "testing_pillars_automation_creating_title",
}

SUB_PILLAR_TITLE = "testing_sub_pillar_automation_create_sub_pillar"

FORM_SUBMIT_BUTTON = 'button[type="submit"]'

OUTLINE_KEYWORD="testing"
OUTLINE_META_TAGS="SEO,automation,playwright"
OUTLINE_META_DESCRIPTION="this is a description"

# =========================
# MAIN AUTOMATION LOGIC 
# =========================

async def login(page):
    await page.goto(LOGIN_URL)

    await page.fill(EMAIL_INPUT_SELECTOR, EMAIL)
    await page.fill(PASSWORD_INPUT_SELECTOR, PASSWORD)

    await page.click(LOGIN_BUTTON_SELECTOR)

    # Wait until login completes (change condition if needed)
    await page.wait_for_load_state("networkidle")


async def add_project(page):
    # 1. Open projects list
    await page.goto(url_1)

    # 2. Open add project form
    await page.goto("https://mahasagar.in/admin/projects/create")

    # 3. Target the correct form
    project_form = page.locator(
        'form[action="https://mahasagar.in/admin/projects"]'
    )
    await project_form.wait_for(state="visible")

    # 4. Fill fields using YOUR dict
    for selector, value in FORM_FIELDS_ADD_PROJECT.items():
        field = project_form.locator(selector)
        await field.wait_for(state="visible")
        await field.fill(value)

    # 5. Click Save (submit)
    await project_form.locator('button[type="submit"]').click()

    # 6. Wait for submit/redirect
    await page.wait_for_load_state("networkidle")

    print("Project added successfully")



async def add_pillars(page):

    await page.goto(url_2)

    await page.select_option(
    '#project_id',
    label='testing_project_automation'
)
    await page.click(ADD_CATEGORY_BUTTON)

    categoryForm = page.locator('#categoryForm')

    await categoryForm.wait_for(state="visible")

    for selector, value in FORM_FIELDS_ADD_CATEGORY.items():
        field = categoryForm.locator(selector)
        await field.wait_for(state="visible")
        await field.fill(value)

    await page.click(SAVE_CATEGORY_BUTTON)

    await page.select_option(
    '#category_id',
    label='testing_pillars_automation_create_category'
)
    pillar_form = page.locator(
        'form[action="https://mahasagar.in/admin/pillars"]'
    )
    await pillar_form.wait_for(state="visible")

    for selector, value in FORM_FIELDS_ADD_TITLE.items():
        field = pillar_form.locator(selector)
        await field.wait_for(state="visible")
        await field.fill(value)

    await pillar_form.locator('button[type="submit"]').click()

    await page.wait_for_load_state("networkidle")

    print("pillar added successfully")

async def create_sub_pillar(page):
    await page.goto(url_2)

    row = page.locator("tr").filter(
        has_text="testing_project_automation"
    ).filter(
        has_text="testing_pillars_automation_create_category"
    ).filter(
        has_text="testing_pillars_automation_creating_title"
    )

    await row.locator('a:has-text("Set Sub-Pillar")').click()

    await page.wait_for_selector('input#title')

    # Fill the sub-pillar title
    await page.fill('input#title', SUB_PILLAR_TITLE)

    # Click Save (submit button inside same form)
    await page.locator(
        'form:has(input#title)'
    ).locator('button[type="submit"]').click()

    # Wait for navigation / save to complete
    await page.wait_for_load_state("networkidle")


async def create_keyword_report(page):
    # Open keyword report page
    await page.goto(url_3)
    await page.goto(ADD_KEYWORD_REPORT_BTN)

    # Select dropdowns
    await page.select_option('#project_id', label='testing_project_automation')
    await page.select_option('#category_id', label='testing_pillars_automation_create_category')
    await page.select_option('#pillar_id', label='testing_pillars_automation_creating_title')
    await page.select_option('#subpillar_id', label='testing_sub_pillar_automation_create_sub_pillar')

    # Keyword data
    keywords = [
        {
            "keyword": "playwright automation",
            "trends": "80",
            "ads": "1500",
            "semrush": "1200",
            "kwfinder": "700",
            "primary": True
        },
        {
            "keyword": "selenium automation",
            "trends": "70",
            "ads": "1100",
            "semrush": "900",
            "kwfinder": "600",
            "primary": False
        }
    ]

    # Fill keyword rows
    for index, data in enumerate(keywords):
        # Click "Add keyword" ONLY if row does not already exist
        if index > 0:
            await page.click('button:has-text("Add keyword")')

        rows = page.locator('#kwContainer > div')
        row = rows.nth(index)

        await row.locator('input[placeholder="Keyword"]').fill(data["keyword"])
        await row.locator('input[placeholder="e.g. 75"]').fill(data["trends"])
        await row.locator('input[placeholder="e.g. 1.2k"]').fill(data["ads"])
        await row.locator('input[placeholder="e.g. 900"]').fill(data["semrush"])
        await row.locator('input[placeholder="e.g. 650"]').fill(data["kwfinder"])

        if data.get("primary"):
            await row.locator('input[type="radio"]').check()

    # Submit form
    await page.click('button[type="submit"]:has-text("Save")')
    await page.wait_for_load_state("networkidle")


async def create_outline(page):
    await page.goto(url_4)
    await page.goto(ADD_OUTLINE_BTN)

    await page.select_option('#project_id', label='testing_project_automation')
    await page.select_option('#category_id', label='testing_pillars_automation_create_category')
    await page.select_option('#pillar_id', label='testing_pillars_automation_creating_title')
    await page.select_option('#subpillar_id', label='testing_sub_pillar_automation_create_sub_pillar')

    outline_form = page.locator('#outlineForm')
    await outline_form.locator('input[placeholder="Primary keyword (optional)"]').fill(OUTLINE_KEYWORD)
    await outline_form.locator('input[placeholder="Comma-separated, e.g. khakhra, snacking"]').fill(OUTLINE_META_TAGS)
    await outline_form.locator('input[placeholder="Short meta description"]').fill(OUTLINE_META_DESCRIPTION)

    OUTLINE_DATA = {
    "h1": "Playwright Automation Guide",
    "h2": [
        {
            "title": "Introduction",
            "h3": [
                "What is Playwright",
                "Why Playwright"
            ]
        },
        {
            "title": "Setup",
            "h3": [
                "Installation",
                "Project Structure",
                "First Test"
            ]
        }
    ]
}

    await outline_form.locator('input[data-h="H1"]').fill(OUTLINE_DATA["h1"])


    for h2_data in OUTLINE_DATA["h2"]:
        # Add H2
        await page.click('#addH2')


        h2_blocks = page.locator('#h2Container > div')
        current_h2 = h2_blocks.nth(-1)


        await current_h2.locator('input[data-h="H2"]').fill(h2_data["title"])


        for h3_title in h2_data.get("h3", []):
            await current_h2.locator('button:has-text("Add H3")').click()

            h3_inputs = current_h2.locator('input[data-h="H3"]')
            await h3_inputs.nth(-1).fill(h3_title)

    await outline_form.locator('button[type="submit"]:has-text("Save")').click()
    await page.wait_for_load_state("networkidle")


async def create_blog(page):
    await page.goto(url_5)
    await page.goto(ADD_BLOG_BTN)

    # Select dropdowns
    await page.select_option('#project_id', label='testing_project_automation')
    await page.select_option('#category_id', label='testing_pillars_automation_create_category')
    await page.select_option('#pillar_id', label='testing_pillars_automation_creating_title')
    await page.select_option('#subpillar_id', label='testing_sub_pillar_automation_create_sub_pillar')



async def main():
    async with async_playwright() as p:
        browser = await p.chromium.launch(
            headless=False,   # Set True for headless execution
            slow_mo=600       # Optional: slow execution for debugging
        )

        context = await browser.new_context()
        page = await context.new_page()

        # Step 1: Login
        await login(page)

        # Step 2: Visit internal URLs
        await add_project(page)
        await add_pillars(page)
        await create_sub_pillar(page)
        await create_keyword_report(page)
        await create_outline(page)
        await create_blog(page)


        await browser.close()


# =========================
# ENTRY POINT
# =========================

if __name__ == "__main__":
    asyncio.run(main())
