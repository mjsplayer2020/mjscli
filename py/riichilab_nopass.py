# ---------------------------------------------------------------------------------------------- 
# 
# プログラム概要 ： mjscli：Mjaiクライアント
# バージョン     ： 0.0.0.0.1(初回作成)
# プログラム名   ： riichilab.py
# 処理概要       ： RiichiLab通信用スクリプト
# Ver0.0.0作成日 ： 2026/11/21 10:37:53
# 最終更新日     ： 2026/11/21 10:37:53
# 
# Copyright (c) 2010-2026 TechMileStoraJP, All rights reserved.
# 
# ---------------------------------------------------------------------------------------------- 

import sys
import asyncio
import json
import websockets
import mjsmodule as mjs

# ---------------------------------------------------------------------------------------------- 
# bot関数
# ---------------------------------------------------------------------------------------------- 
async def bot(url: str):
    async with websockets.connect(url, additional_headers=HEADERS) as ws:
        type = None
        while True:
            msg_org = await ws.recv()
            msg = json.loads(msg_org)
            msg_org = msg_org + "\n"
            type = msg["type"]
            # type確認
            if (type == "request_action"):
              resp = json.loads(resp)
              if "request_id" in msg:
                resp["request_id"] = msg["request_id"]
              await ws.send(json.dumps(resp))
            elif (type == "action_ack"):
              pass
            elif (type == "end_game"):
              break
            else:
              resp = mjs.react(msg_org)

# ---------------------------------------------------------------------------------------------- 
# メイン処理
# ---------------------------------------------------------------------------------------------- 
# プレーヤIDの定義
ply_id = int(sys.argv[1])
ret = mjs.init(ply_id)

# bot処理
TOKEN = ""
HEADERS = {"Authorization": f"Bearer {TOKEN}"}
#asyncio.run(bot("wss://game.riichi.dev/ws/validate"))
asyncio.run(bot("wss://game.riichi.dev/ws/ranked"))
