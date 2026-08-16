import time
from core.response import Response

class Monitor:
    logs = []
    start_time = time.time()

    @classmethod
    def add_log(cls, method, path, status_code, duration):
        cls.logs.append({
            "time": time.strftime('%H:%M:%S'),
            "method": method,
            "path": path,
            "status_code": status_code,
            "duration": f"{duration:.4f}"
        })
        if len(cls.logs) > 100:
            cls.logs.pop(0)

    @classmethod
    def get_uptime(cls):
        return round(time.time() - cls.start_time, 2)

def monitor_dashboard_view(request):
    rows = ""
    for log in reversed(Monitor.logs):
        color = "#4ade80" if str(log['status_code']).startswith("2") else "#f87171"
        rows += f"""
        <tr>
            <td>{log['time']}</td>
            <td><strong>{log['method']}</strong></td>
            <td>{log['path']}</td>
            <td style="color: {color}; font-weight: bold;">{log['status_code']}</td>
            <td>{log['duration']}s</td>
        </tr>
        """
        
    html_content = f"""
    <!DOCTYPE html>
    <html lang="az">
    <head>
        <meta charset="UTF-8">
        <title>MVT System Monitor</title>
        <style>
            body {{
                font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
                background-color: #121212;
                color: #e0e0e0;
                margin: 0;
                padding: 30px;
            }}
            .container {{
                max-width: 900px;
                margin: 0 auto;
                background: #1e1e1e;
                padding: 20px;
                border-radius: 10px;
                box-shadow: 0 4px 10px rgba(0,0,0,0.5);
            }}
            h1 {{ border-bottom: 2px solid #333; padding-bottom: 10px; color: #ffffff; }}
            .stats {{ margin-bottom: 20px; font-size: 16px; color: #a0a0a0; }}
            table {{ width: 100%; border-collapse: collapse; margin-top: 10px; }}
            th, td {{ padding: 12px; text-align: left; border-bottom: 1px solid #333; }}
            th {{ background-color: #2c2c2c; color: #ffffff; font-weight: 600; }}
            tr:hover {{ background-color: #252525; }}
        </style>
    </head>
    <body>
        <div class="container">
            <h1>Monitoring UI</h1>
            <div class="stats">
                <strong>Uptime:</strong> {Monitor.get_uptime()} saniyə | 
                <strong>Requests:</strong> {len(Monitor.logs)}
            </div>
            <table>
                <tr>
                    <th>Vaxt</th>
                    <th>Metod</th>
                    <th>URL Path</th>
                    <th>Status</th>
                    <th>Sürət</th>
                </tr>
                {rows}
            </table>
        </div>
    </body>
    </html>
    """
    return Response(content=html_content, content_type="text/html")