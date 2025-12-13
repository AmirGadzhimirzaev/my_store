from http.server import BaseHTTPRequestHandler, HTTPServer
import os
import mimetypes

hostName = "localhost"
serverPort = 8080


class MyServer(BaseHTTPRequestHandler):

    def do_GET(self):
        # Определяем путь к файлу
        if self.path == '/':
            filepath = "../pages/contacts.html"
        else:
            filepath = ".." + self.path  # или используйте os.path.join

        # Проверяем существование файла
        if os.path.exists(filepath):
            self.send_response(200)

            # Определяем MIME-тип
            mime_type, _ = mimetypes.guess_type(filepath)
            if mime_type:
                self.send_header("Content-type", mime_type)
            else:
                self.send_header("Content-type", "text/html; charset=utf-8")

            self.end_headers()

            # Отправляем файл в бинарном режиме
            with open(filepath, "rb") as f:
                self.wfile.write(f.read())
        else:
            # Файл не найден
            self.send_response(404)
            self.send_header("Content-type", "text/html; charset=utf-8")
            self.end_headers()
            self.wfile.write(bytes("File not found", "utf-8"))


if __name__ == '__main__':
    webServer = HTTPServer((hostName, serverPort), MyServer)
    print("Server started http://%s:%s" % (hostName, serverPort))

    try:
        webServer.serve_forever()
    except KeyboardInterrupt:
        pass

    webServer.server_close()
    print("Server stopped.")
