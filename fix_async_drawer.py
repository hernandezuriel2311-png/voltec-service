c = open("app_flet.py").read()
c = c.replace(
    "    def abrir_drawer(_e=None):\n        page.show_drawer()",
    "    async def abrir_drawer(_e=None):\n        await page.show_drawer()"
)
c = c.replace(
    "        page.close_drawer()\n        page.update()",
    "        page.run_task(page.close_drawer)\n        page.update()"
)
open("app_flet.py", "w").write(c)
print("ASYNC DRAWER OK")
