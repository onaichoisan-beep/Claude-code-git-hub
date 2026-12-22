import certifi,os,asyncio,sys
if os.path.exists("/root/.ccr/ca-bundle.crt"): certifi.where=lambda:"/root/.ccr/ca-bundle.crt"
import edge_tts
L=dict(c1="They were finishing a song about an old friend.",
c2="He'd started it all with them. He gave the band its name... and wrote their first songs.",
c3="Then slowly... something behind his eyes went out.",
c4="And one night, on the way to a show, they just... didn't pick him up.",
c5="Seven years later, a stranger sat down behind them. No hair. No eyebrows. And no one knew who he was.",
c6="Until someone finally saw it.",
c7="It was him.",
c8="It was Syd.",
c9="The band was Pink Floyd. And the song...",
c10="Shine On You Crazy Diamond.",
c11="Sometimes, you miss someone... who's sitting right in front of you.")
async def one(k,t):
    for _ in range(5):
        try:
            await asyncio.wait_for(edge_tts.Communicate(t,"en-US-AndrewNeural",rate="-7%",proxy=os.environ.get("HTTPS_PROXY")).save(f"full/{k}.mp3"),25)
            if os.path.getsize(f"full/{k}.mp3")>2000: return
        except Exception as e: err=repr(e)[:80]
        await asyncio.sleep(1.5)
    print("FAILED",k,err)
async def m():
    s=asyncio.Semaphore(3)
    async def g(k,t):
        async with s: await one(k,t)
    await asyncio.gather(*[g(k,t) for k,t in L.items() if not os.path.exists(f"full/{k}.mp3") or os.path.getsize(f"full/{k}.mp3")<2000])
asyncio.run(m())
