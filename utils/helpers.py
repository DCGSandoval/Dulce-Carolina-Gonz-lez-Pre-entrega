from selenium import webdriver #driver para guardar variable, metodos, para comunic con web
from webdriver_manager.chrome import ChromeDriverManager #para que conecte autom. con mi versión de chrome
from selenium.webdriver.chrome.service import Service #instala la versió correcta de mi navegador
from selenium.webdriver.common.by import By #para buscar elementos
from selenium.webdriver.support.ui import WebDriverWait #para usar las esperas explícitas
from selenium.webdriver.support import expected_conditions as EC #condiciones

#se define la función para que retorne el driver
def get_driver():
    service = Service(ChromeDriverManager().install())
    driver = webdriver.Chrome(service=service)
    return driver

#para loguearse
def login(driver, username, password):
    
    wait = WebDriverWait(driver, 10) #espera 10 seg mientras carga la pag

    driver.get("https://www.saucedemo.com/") #busca la página
    #permite escribir el send_keys
    wait.until(
        EC.presence_of_element_located((By.ID, "user-name"))     
    ).send_keys(username) #busca primero si existe el elemento ID con valor "user_name en el dom"

    wait.until(
        EC.presence_of_element_located((By.ID, "password")) #esta forma es más profesional que la siguiente    
    ).send_keys(password) 

    #otra forma de buscar sin usar EC, no valida si está el elemento
    driver.find_element(By.ID, "login-button").click()
