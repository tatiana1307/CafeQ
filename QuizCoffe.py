from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
import time
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.common.action_chains import ActionChains

# Crear una instancia de ActionChains para hacer doble clic
driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))

print("Abriendo https://coffee-cart.app/...")
driver.get("https://coffee-cart.app/")
driver.maximize_window()
driver.save_screenshot("00_pagina_inicial.png")
time.sleep(2)

#prueba para ver mostrar el  pop de si quiere o no agregar , la prueba es que NO lo agregue 
print("Prueba 1: No agregar café Moca")
add_Coffe_moca = driver.find_element(By.XPATH, "//*[@id='app']/div[2]/ul/li[1]/div/div/div[1]")
actions = ActionChains(driver) 
actions.context_click(add_Coffe_moca).click().perform()
time.sleep(2)
driver.save_screenshot("01_dialogo_moca.png")
option_no=driver.find_element(By.XPATH, "//*[@id='app']/dialog/form/button[2]")
actions.click(option_no).perform()
time.sleep(2)
driver.save_screenshot("02_moca_rechazado.png")

#prueba para ver mostrar el  pop de si quiere o no agregar , la prueba es que SI lo agregue 
print("Prueba 2: Sí agregar café Americano")
add_Coffe_Americano=driver.find_element(By.XPATH, "//*[@id='app']/div[2]/ul/li[6]/div/div/div[1]")
actions.context_click(add_Coffe_Americano).click().perform()
time.sleep(2)
driver.save_screenshot("03_dialogo_americano.png")
option_si=driver.find_element(By.XPATH, "//*[@id='app']/dialog/form/button[1]")
actions.click(option_si).perform()
time.sleep(2)
driver.save_screenshot("04_americano_agregado.png")

#prueba para que agregue un cafe al carrito //PRUEBA DE FLAT WHITE
print("Prueba 3: Agregar café Flat White")
add_Coffe_flatWhite=driver.find_element(By.XPATH, "//*[@id='app']/div[2]/ul/li[5]/div/div/div[1]")
actions.move_to_element(add_Coffe_flatWhite).click().perform()
time.sleep(2)
driver.save_screenshot("05_flat_white_agregado.png")

#prueba para que agregue un cafe al carrito //MACCHIATO
print("Prueba 4: Agregar café Macchiato")
add_Coffe_Macchiato=driver.find_element(By.XPATH, "//*[@id='app']/div[2]/ul/li[2]/div/div/div[1]")
actions.move_to_element(add_Coffe_Macchiato).click().perform()
time.sleep(2)
driver.save_screenshot("06_macchiato_agregado.png")

#prueba de que : Una vez agregado al carrito tres cafes, se muestre una ventana de descuento //PRUEBA DE SI
print("Prueba 5: Diálogo de descuento")
wait = WebDriverWait(driver, 10)
try:
    # Esperar a que aparezca el diálogo de descuento
    option_descuento_si = wait.until(EC.element_to_be_clickable((By.XPATH, "//*[@id='app']/div[2]/div[2]/button[1]")))
    driver.save_screenshot("07_dialogo_descuento.png")
    actions.click(option_descuento_si).perform()
    time.sleep(2)
    driver.save_screenshot("08_descuento_aceptado.png")
    print("✓ Diálogo de descuento manejado correctamente")
except Exception as e:
    print(f"✗ Error en diálogo de descuento: {e}")
    driver.save_screenshot("07_error_descuento.png")


# Continuar con el flujo de compra
print("Continuando con flujo de compra...")
w = WebDriverWait(driver, 10)
productos = w.until(EC.presence_of_all_elements_located((By.CLASS_NAME, "cup-body")))
for p in productos[:3]:
    p.click()
    time.sleep(1)
driver.save_screenshot("09_productos_adicionales.png")
time.sleep(1)
try:
    boton_yes = w.until(EC.element_to_be_clickable((By.CLASS_NAME, "yes")))
    boton_yes.click()
    driver.save_screenshot("10_promo_adicional.png")
except:
    print("No se encontró promoción adicional")
cart = w.until(EC.element_to_be_clickable((By.CSS_SELECTOR, "a[aria-label='Cart page']")))
cart.click()
driver.save_screenshot("11_carrito_completo.png")
time.sleep(3)
checkout = w.until(EC.element_to_be_clickable((By.CLASS_NAME, "pay")))
checkout.click()
driver.save_screenshot("12_total_compra.png")
print("Llenando formulario de compra...")
nombre = w.until(EC.presence_of_element_located((By.NAME, "name")))
nombre.send_keys("Sebastian Villalba")
time.sleep(1)
correo = driver.find_element(By.NAME, "email")
correo.send_keys("sebastian@elmaspercho.com")
time.sleep(1)
driver.save_screenshot("13_formulario_llenado.png")

# Esperar a que el botón esté clickeable
try:
    confirmar = wait.until(EC.element_to_be_clickable((By.CLASS_NAME, "confirm")))
    confirmar.click()
    time.sleep(2)
    driver.save_screenshot("14_confirmacion_final.png")
    print("✓ Formulario confirmado exitosamente")
except Exception as e:
    print(f"✗ Error al hacer clic en confirmar: {e}")
    # Intentar con XPath alternativo (sin elementos font)
    try:
        confirmar = driver.find_element(By.ID, "submit-payment")
        confirmar.click()
        time.sleep(2)
        driver.save_screenshot("14_confirmacion_final.png")
        print("✓ Formulario confirmado con XPath alternativo")
    except Exception as e2:
        print(f"✗ Error con XPath alternativo: {e2}")
        # Último intento con selector más genérico
        try:
            confirmar = driver.find_element(By.XPATH, "//button[@type='submit']")
            confirmar.click()
            time.sleep(2)
            driver.save_screenshot("14_confirmacion_final.png")
            print("✓ Formulario confirmado con selector genérico")
        except Exception as e3:
            print(f"✗ Error con selector genérico: {e3}")
            driver.save_screenshot("14_error_confirmar.png")
time.sleep(3)
print("✓ Todas las pruebas completadas con screenshots")
driver.quit()




    
    
