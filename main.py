from playwright.sync_api import sync_playwright
import random, string, time

SUBREDDITS = ["python", "programming", "webdev", "learnprogramming", "technology", "gaming", "music", "movies", "news", "science"]

def rand_str(n=8):
    return ''.join(random.choices(string.ascii_lowercase + string.digits, k=n))

def create_account(page):
    username = "qa_" + rand_str()
    password = rand_str(10) + "!1A"
    email = username + "@mailinator.com"

    page.goto("https://www.reddit.com/register/")
    page.fill('input[name="email"]', email)
    page.click('button[type="submit"]')
    time.sleep(1)
    page.fill('input[name="username"]', username)
    page.fill('input[name="password"]', password)
    page.fill('input[name="passwordConfirm"]', password)
    page.click('button[type="submit"]')
    time.sleep(2)
    print(f"created: {username} / {password}")
    return username, password

def follow_subreddits(page):
    for sub in random.sample(SUBREDDITS, k=random.randint(3, 6)):
        page.goto(f"https://www.reddit.com/r/{sub}/")
        try:
            page.click('button:has-text("Join")', timeout=3000)
        except:
            pass
        time.sleep(1)

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    page = browser.new_page()
    username, password = create_account(page)
    follow_subreddits(page)
    browser.close()
