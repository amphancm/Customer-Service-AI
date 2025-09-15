from playwright.sync_api import sync_playwright, expect
import time

def run(playwright):
    browser = playwright.chromium.launch(headless=True)
    context = browser.new_context()
    page = context.new_page()

    # Navigate to the login page and log in
    page.goto("http://localhost:5173/login")
    page.get_by_placeholder("Enter your username").fill("admin")
    page.get_by_placeholder("Enter your password").fill("admin")
    page.get_by_role("button", name="Login").click()

    # Wait for navigation to the home page
    page.wait_for_url("http://localhost:5173/", timeout=30000)

    # Set the viewport to a small size
    page.set_viewport_size({"width": 375, "height": 667})

    # Take a screenshot of the page with the sidebar closed
    page.screenshot(path="jules-scratch/verification/sidebar_closed.png")

    # Click the hamburger menu button to open the sidebar
    page.get_by_role("button", name="menu").click()

    # Take a screenshot of the page with the sidebar open
    page.screenshot(path="jules-scratch/verification/sidebar_open_mobile.png")

    # Set the viewport to a large size
    page.set_viewport_size({"width": 1280, "height": 720})

    # Take a screenshot of the page with the sidebar open
    page.screenshot(path="jules-scratch/verification/sidebar_open_desktop.png")

    # Navigate to the settings page
    page.goto("http://localhost:5173/setting")

    # Verify Together API models
    page.get_by_text("Api Model").click()
    page.get_by_label("Domain Name").select_option("https://api.together.xyz/v1")
    expect(page.get_by_label("Model Name")).to_contain_text("amphancm/Qwen2.5-14B-Instruct-test1_8b-1d3d9efd")

    # Verify Ollama models
    page.get_by_text("Local Model").click()
    expect(page.get_by_label("Model Name")).to_contain_text("tinyllama")

    # Select a local model and save
    page.get_by_label("Model Name").select_option("tinyllama:latest")
    page.get_by_role("button", name="Save").click()

    # Navigate back to the home page and send a message
    page.goto("http://localhost:5173/")
    page.get_by_placeholder("Send a message...").fill("Hello")
    page.get_by_role("button", name="send").click()

    # Wait for the response and take a screenshot
    time.sleep(5)
    page.screenshot(path="jules-scratch/verification/chat_with_local_model.png")


    browser.close()

with sync_playwright() as playwright:
    run(playwright)
