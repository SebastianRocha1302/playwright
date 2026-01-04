from playwright.sync_api import Playwright, sync_playwright, TimeoutError

def run(playwright: Playwright) -> None:
    browser = playwright.chromium.launch(headless=False)
    context = browser.new_context()
    page = context.new_page()
    page.goto("https://www.farmatodo.com.co/")

    # Función reusable para cerrar modales opcionales
    def cerrar_modal_opcional(nombre_boton: str, timeout: int = 5000):
        try:
            boton = page.get_by_role("button", name=nombre_boton)
            if boton.is_visible(timeout=timeout):
                boton.click()
        except TimeoutError:
            # No pasa nada si el modal no aparece
            pass

    # Cerrar modal inicial si aparece
    cerrar_modal_opcional("Close Message")

    # Ir a Ofertas Prime
    page.locator("a").filter(has_text="Ofertas Prime").click()

    # Abrir producto
    page.get_by_role(
        "link", name="Ver detalles de Arequipe Alpina Fracción x 50 gr"
    ).click()

    # Ir directamente a la página del producto (opcional)
    page.goto("https://www.farmatodo.com.co/producto/1004216-arequipe-alpina-fraccion-x-50-gr")

    # Agregar producto al carrito
    page.get_by_role("button", name="Agregar producto").click()

    # Ir al carrito
    page.locator("#nav-bar-cart-redirect").click()

    # Cerrar modal en carrito si aparece
    cerrar_modal_opcional("Close Message")

    # Ir a pagar
    page.get_by_role("button", name="Ir a pagar").click()

    # Mantener navegador abierto para inspección
    input("Navegador abierto, presiona Enter para cerrar...")

    context.close()
    browser.close()


with sync_playwright() as playwright:
    run(playwright)
