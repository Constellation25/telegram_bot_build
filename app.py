from fastapi import FastAPI
app=FastAPI(title='telegram_bot_build')
@app.get('/api/health')
def h(): return {'status':'ok','node':'telegram_bot_build'}
