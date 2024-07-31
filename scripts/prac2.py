from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import NoSuchElementException, TimeoutException, ElementClickInterceptedException,WebDriverException
from selenium.webdriver.chrome.options import Options
import html
from selenium.webdriver.common.keys import Keys
from telegram_bot import send_message
import time
import re
from config import config
import discord
TOKEN = 'YOUR_DISCORD_BOT_TOKEN'
CHANNEL_ID = YOUR_DISCORD_CHANNEL_ID  # Replace with your channel ID

intents = discord.Intents.default()
intents.message_content = True
client = discord.Client(intents=intents)

async def send_discord_message(message):
    channel = client.get_channel(CHANNEL_ID)
    await channel.send(message)

@client.event
async def on_ready():
    print(f'Logged in as {client.user}')

    service = Service(executable_path="../driver/chromedriver.exe")


    # Create ChromeOptions object
    chrome_options = webdriver.ChromeOptions()
    prefs = {"profile.default_content_setting_values.notifications": 2}
    chrome_options.add_experimental_option("prefs", prefs)
    chrome_options.add_argument("--disable-popup-blocking")
    chrome_options.add_argument("user-agent=Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Ubuntu Chromium/121.0.6167.140 Chrome/121.0.6167.140 Safari/537.36")

    if config["headless"] ==0:
        chrome_options.add_argument("--headless")  # Enable headless mode
        chrome_options.add_argument("--disable-gpu")  # Disable GPU usage as it's not needed in headless mode


    # Create WebDriver instance with configured ChromeOptions
    driver = webdriver.Chrome(options=chrome_options)

    # driver.get("https://www.facebook.com")
    driver.get("https://www.facebook.com/login/")

    input_element=WebDriverWait(driver, 20).until(
        EC.presence_of_element_located((By.ID, "email"))
    )

    # input_element = driver.find_element(By.ID, "email")
    input_element.clear()

    input_element.send_keys(config["fbuser"] )

    input_element = driver.find_element(By.ID, "pass")
    input_element.clear()

    input_element.send_keys(config["fbpass"])


    # link = driver.find_element(By.XPATH, '/html/body/div[1]/div[1]/div[1]/div/div/div/div[2]/div/div[1]/form/div[2]/button')
    link = driver.find_element(By.XPATH, '/html/body/div[1]/div[1]/div[1]/div/div[2]/div[2]/form/div/div[3]/button')
    link.click()

    time.sleep(3)
    driver.get("https://www.facebook.com/marketplace")


    time.sleep(10)
    productlinks=[]
    iterationNum=1
    j=0
    cities=["Pittsburgh, Pennsylvania","Milwaukee, Wisconsin","Minneapolis, Minnesota","Detroit, Michigan","IOWA"]
    while True:
        print(f"Checking {iterationNum} time")
        for city in cities:
            j=j+1
            time.sleep(3)
            # Marketplace Search 
            link=WebDriverWait(driver, 5).until(
                EC.element_to_be_clickable((By.XPATH, "//input[contains(@placeholder,'Search Marketplace')]"))
            )
            link.send_keys(Keys.CONTROL + "a")
            link.send_keys(Keys.DELETE)

            link.send_keys("Table pool")
            link.send_keys(Keys.ENTER)
            # Location CLick menu 
            link=WebDriverWait(driver, 5).until(
                EC.element_to_be_clickable((By.XPATH, "/html/body/div[1]/div/div[1]/div/div[3]/div/div/div[1]/div[1]/div[1]/div/div[3]/div[1]/div[2]/div[3]/div[2]/div[1]"))
            )
            link.click()

            # Enter City name Location input field 
            link=WebDriverWait(driver, 5).until(
                EC.element_to_be_clickable((By.XPATH, "/html/body/div[1]/div/div[1]/div/div[4]/div/div/div[1]/div/div[2]/div/div/div/div[3]/div/div[1]/div[2]/div/div/div/div/div/div/div/label/input"))
            )
            link.click()

            
            link.send_keys(city)
            time.sleep(3)
            print("Checking for :", city)

            # Select the first option 
            link=WebDriverWait(driver, 15).until(
                EC.element_to_be_clickable((By.XPATH, "/html/body/div[1]/div/div[1]/div/div[4]/div/div/div[1]/div/div[3]/div/div/div[1]/div[1]/div/ul/li[1]"))
            )

            link.click()

            # click on apply button 
            link=WebDriverWait(driver, 5).until(
                EC.element_to_be_clickable((By.XPATH, "/html/body/div[1]/div/div[1]/div/div[4]/div/div/div[1]/div/div[2]/div/div/div/div[4]/div/div[2]/div/div/div/div/div/div"))
            )
            link.click()

            # find the max amount field in the right side below of marketplace search 
            link=WebDriverWait(driver, 5).until(
                EC.element_to_be_clickable((By.XPATH, "/html/body/div[1]/div/div[1]/div/div[3]/div/div/div[1]/div[1]/div[1]/div/div[3]/div[1]/div[2]/div[3]/div[2]/div[2]/div[3]/div[2]/span[2]/label/input"))
            )
            link.send_keys("1000")
            link.send_keys(Keys.ENTER)

            # Availibiliy Checks below the max amount 
            time.sleep(3)
            link=WebDriverWait(driver, 5).until(
                EC.element_to_be_clickable((By.XPATH, '//*[@id="seo_filters"]/div[2]/div[8]'))
            )
            driver.execute_script("arguments[0].scrollIntoView();", link)
            try:
                WebDriverWait(driver, 5).until(
                    EC.presence_of_element_located((By.XPATH, '//*[@id="seo_filters"]/div[2]/div[9]/div/div[1]/div[2]/div'))
                ).click()
            except WebDriverException as e:
                    link=WebDriverWait(driver, 5).until(
                    EC.presence_of_element_located((By.XPATH, '//*[@id="seo_filters"]/div[2]/div[8]'))
                ).click()
                    WebDriverWait(driver, 5).until(
                    EC.presence_of_element_located((By.XPATH, '//*[@id="seo_filters"]/div[2]/div[9]/div/div[1]/div[2]/div'))
                ).click()
            driver.execute_script("window.scrollTo(0,document.body.scrollHeight)")
            time.sleep(10)
            driver.execute_script("window.scrollTo(0,document.body.scrollHeight)")    

            try:
                elements =driver.find_elements(By.XPATH, '//div/div/div[2]/div[.//span[contains(translate(text(), "ABCDEFGHIJKLMNOPQRSTUVWXYZ", "abcdefghijklmnopqrstuvwxyz"), "pool table")]]')

                for element in elements:
                    # print(element.text)
                    try:
                        a_tag = element.find_element(By.TAG_NAME, 'a')
            
                        # If an <a> tag is found, get the href attribute
                        href_value = a_tag.get_attribute("href")
                        
                        price_match = re.search(r'(\$\d+|Free)', element.text, re.IGNORECASE)
                        if price_match:
                            price = price_match.group(0)
                            
                            # Extract the rest of the text after the price
                            remaining_text = element.text[price_match.end():].strip()
                            
                            # Split the remaining text by lines to get category and location
                            lines = remaining_text.splitlines()
                            lines = [line.strip() for line in lines if line.strip()]  # Clean up any extra whitespace or empty lines
                            
                            if len(lines) >= 2:
                                category = lines[0]
                                location = lines[1]
                                
                                # print("Price:", price)
                                # print("Category:", category)
                                # print("Location:", location)
                                # print("Found href:", href_value)
                                # telegram_message=''
                            
                                # telegram_message=telegram_message+f' \n<b>Price: </b>{price}'
                                # telegram_message=telegram_message+f' \n<b>Category: </b>{category}'
                                # telegram_message=telegram_message+f' \n<b>Location: </b>{location}'
                                # telegram_message=telegram_message+f'\n<b>Click</b> <a href="{href_value}"> Here</a>\n '
                                # print(telegram_message)
                                # send_message(telegram_message, config["chatID"])
                                discord_message = (
                                    f"**Price:** {price}\n"
                                    f"**Category:** {category}\n"
                                    f"**Location:** {location}\n"
                                    f"[Click Here]({href_value})"
                                )

                                await send_discord_message(discord_message)
                            else:
                                print("Could not find category and location.")
                        else:
                            print("No price found")
                    except NoSuchElementException as e:
                        # print(e)
                        pass
            except TimeoutException as e:
                print("Possible Internet connection problem:")
            time.sleep(config["reloadTime"])
            driver.refresh()
            time.sleep(500)
            print("sameemAmjad")
        iterationNum+=1    
    await client.close()
# Start the Discord bot
client.run(TOKEN)    
