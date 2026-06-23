from playwright.sync_api import sync_playwright
import random, string, time, urllib.request
import psycopg2

SUBREDDITS = ["python", "programming", "webdev", "learnprogramming", "technology", "gaming", "music", "movies", "news", "science"]

DB = "dbname=reddit_qa user=postgres host=localhost"

def rand_str(n=8):
    return ''.join(random.choices(string.ascii_lowercase + string.digits, k=n))

def get_ip():
    return urllib.request.urlopen("https://api.ipify.org").read().decode()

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
    return username, password, email

def follow_subreddits(page):
    joined = []
    for sub in random.sample(SUBREDDITS, k=random.randint(3, 6)):
        page.goto(f"https://www.reddit.com/r/{sub}/")
        try:
            page.click('button:has-text("Join")', timeout=3000)
            joined.append(sub)
        except:
            pass
        time.sleep(1)
    return joined

def save_user(username, password, email, ip, subreddits):
    conn = psycopg2.connect(DB)
    cur = conn.cursor()
    cur.execute(
        "INSERT INTO qa_user_accs (username, password, email, ip_address, subreddits) VALUES (%s, %s, %s, %s, %s)",
        (username, password, email, ip, subreddits)
    )
    conn.commit()
    cur.close()
    conn.close()
    print(f"saved to db: {username}")

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    page = browser.new_page()
    username, password, email = create_account(page)
    subreddits = follow_subreddits(page)
    browser.close()

ip = get_ip()
save_user(username, password, email, ip, subreddits)
