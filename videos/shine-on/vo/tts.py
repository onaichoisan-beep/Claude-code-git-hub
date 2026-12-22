import certifi,os
if os.path.exists("/root/.ccr/ca-bundle.crt"): certifi.where=lambda:"/root/.ccr/ca-bundle.crt"  # cloud proxy CA
import edge_tts,asyncio,sys,os
A="What if you wrote a song... for someone you'd lost. And they walked in... and you didn't recognize them?"
B="In June 1975, a band was at Abbey Road."
async def one(v,k,t):
    try: await asyncio.wait_for(edge_tts.Communicate(t,v,rate="-6%",proxy=os.environ.get("HTTPS_PROXY")).save(f"{v}-{k}.mp3"),35); print(v,k,"ok")
    except Exception as e: print(v,k,repr(e)[:200])
async def m(): await asyncio.gather(*[one(v,k,t) for v in("en-US-AndrewNeural",) for k,t in(("A",A),("B",B))])
asyncio.run(m())
