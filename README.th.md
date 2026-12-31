# สร้าง Claude Code แบบง่ายไว้ใช้เอง

[English](README.md) | **ภาษาไทย**

ในแล็บนี้ นิสิตจะสร้าง Claude Code ฉบับมินิด้วย Python เมื่อทำเสร็จแล้ว นิสิตจะสั่งให้มันอ่านไฟล์ แก้โค้ด และเขียนโปรแกรมให้จริง

Coding agent ประกอบด้วย LLM เครื่องมือ (tool) ไม่กี่อย่าง และลูป (loop) โดยทำงานดังนี้:

1. นิสิตพิมพ์คำสั่ง เช่น `What is in hello.py?`
2. LLM ตอบกลับเป็นข้อความที่ขอใช้ tool: `tool: read_file({"filename": "hello.py"})`
3. โค้ด Python ของนิสิตรัน tool นั้น แล้วส่งผลลัพธ์กลับไปให้ LLM
4. ทำข้อ 2 และ 3 ซ้ำ จนกว่า LLM จะตอบโดยไม่ขอใช้ tool

LLM ไม่ได้แตะต้องไฟล์ของนิสิตโดยตรง มีแต่โค้ดของนิสิตเท่านั้นที่ทำ

โปรแกรมส่วนใหญ่เขียนไว้ให้แล้ว นิสิตต้องเติม 3 ส่วนใน `coding_agent.py`:

| TODO | ส่วนที่ต้องเขียน | หน้าที่ |
|---|---|---|
| 1 | `extract_tool_invocations` | หาคำสั่งเรียก tool ในคำตอบของ LLM |
| 2 | ลูปใน `run_coding_agent_loop` | รัน tool และส่งผลลัพธ์กลับไป |
| 3 | `edit_file_tool` | ทำให้ agent แก้ไขไฟล์ได้ |

จากนั้นนิสิตจะใช้ agent ของตัวเองสร้างเกมเล็ก ๆ ชื่อ `guess.py`

สิ่งที่ต้องส่งคือ `coding_agent.py`, `guess.py` และคำอธิบายใน `answer.md` โดยคะแนนจะพิจารณาจากคำอธิบายและเกม (ดู[การให้คะแนน](#การให้คะแนน))

## ขั้นที่ 1: เตรียมเครื่องมือ

ต้องใช้ Python 3.9 ขึ้นไป ไม่ต้องติดตั้ง Python package เพิ่ม

**ถ้าใช้ Windows** ให้ใช้ PowerShell กับทุกคำสั่ง และพิมพ์ `python` แทน `python3` ทุกครั้ง

1. ตรวจเวอร์ชันของ Python:

   ```
   python3 --version
   ```

2. Fork repository นี้บน GitHub จากนั้น clone fork ของนิสิต:

   ```
   git clone https://github.com/YOUR_USERNAME/ai4swcon-building-claude-code.git
   cd ai4swcon-building-claude-code
   ```

3. เลือกวิธีรัน LLM **1 วิธี** แล้วทำตามหัวข้อของวิธีนั้นด้านล่าง:

   | ตัวเลือก | LLM ทำงานที่ไหน | สิ่งที่ต้องมี | ค่าใช้จ่าย |
   |---|---|---|---|
   | [A: OMP](#ตัวเลือก-a-omp-กับ-gemini-ของจุฬาฯ) (ค่าเริ่มต้น) | บริการ Gemini ของจุฬาฯ | เครือข่ายหรือ VPN ของจุฬาฯ | นิสิตใช้ฟรี |
   | [B: OpenAI](#ตัวเลือก-b-openai-api-key) | เซิร์ฟเวอร์ของ OpenAI | OpenAI API key | จ่ายตามการใช้งาน |
   | [C: Ollama](#ตัวเลือก-c-ollama-บนเครื่องของนิสิต) | คอมพิวเตอร์ของนิสิตเอง | พื้นที่ดิสก์ประมาณ 5 GB และหน่วยความจำ 8 GB ขึ้นไป | ฟรี |

   ถ้าไม่แน่ใจ ให้เลือกตัวเลือก A ทั้งสามตัวเลือกใช้ TODO เดียวกัน และตัวเลือกไม่มีผลต่อคะแนน ส่วน Claude Pro subscription ไม่รวมสิทธิ์การใช้งาน API จึงใช้กับแล็บนี้ไม่ได้

การตั้งค่าด้านล่างอยู่จนกว่าจะปิด terminal เท่านั้น **ต้องตั้งค่าใหม่ทุกครั้งที่เปิด terminal ใหม่**

### ตัวเลือก A: OMP กับ Gemini ของจุฬาฯ

ตัวเลือกนี้ไม่ต้องสมัครสมาชิกบริการ AI ใด ๆ OMP (Oh My Pi) จะส่งข้อความไปยังโมเดล Gemini ที่จุฬาฯ จัดให้

1. ติดตั้ง OMP ตาม[คู่มือติดตั้ง OMP](https://docs.google.com/document/d/19zc8dmwwQxGrRPYbtlwZHOHY7vP_Bjqw_ArqzRI80i0/edit?usp=sharing) ให้อ่านภาพรวมก่อน แล้วทำตามแท็บ Mac หรือ Windows ให้ครบ (ให้นิสิตข้ามแบบฝึกหัดสร้างเกมไป)

   `AUTH_TOKEN` เป็นข้อมูลส่วนตัวของนิสิต ห้ามใส่ไว้ใน repository นี้

2. โมเดลนี้ใช้ได้เฉพาะในเครือข่ายของจุฬาฯ เท่านั้น ให้เชื่อมต่อเครือข่ายหรือ [VPN](https://www.it.chula.ac.th/service/cunet-vpn-service/) ของมหาวิทยาลัย แล้วตรวจว่า OMP ติดต่อกับโมเดลได้:

   ```
   omp -p --model gemini-4-argon "Say hi"
   ```

   ควรเห็นคำตอบสั้น ๆ ถ้าไม่เห็น ให้ดู[การแก้ปัญหา](#การแก้ปัญหา)

3. เลือกผู้ให้บริการและโมเดล

   Mac:

   ```
   export LLM_PROVIDER="omp"
   export OMP_MODEL="gemini-4-argon"
   ```

   Windows:

   ```
   $env:LLM_PROVIDER = "omp"
   $env:OMP_MODEL = "gemini-4-argon"
   ```

### ตัวเลือก B: OpenAI API key

API คิดเงินแยกจาก ChatGPT การสมัครสมาชิก ChatGPT ไม่รวมสิทธิ์การใช้งาน API

1. สร้าง key ที่[หน้า API keys](https://platform.openai.com/api-keys) บัญชีของนิสิตต้องมีเครดิตสำหรับ API

   API key เป็นข้อมูลส่วนตัว ใครที่มี key นี้ก็ใช้เงินของนิสิตได้ ห้ามใส่ไว้ในโค้ดหรือใน repository นี้

2. เลือกผู้ให้บริการและตั้งค่า key

   Mac:

   ```
   export LLM_PROVIDER="openai"
   export OPENAI_API_KEY="YOUR_KEY"
   ```

   Windows:

   ```
   $env:LLM_PROVIDER = "openai"
   $env:OPENAI_API_KEY = "YOUR_KEY"
   ```

แล็บนี้ใช้ `gpt-6-luna` ซึ่งเป็นโมเดลราคาถูก ถ้าต้องการใช้[โมเดลอื่น](https://developers.openai.com/api/docs/models) ให้ตั้งค่า `OPENAI_MODEL` ด้วยวิธีเดียวกัน

### ตัวเลือก C: Ollama บนเครื่องของนิสิต

Ollama รัน LLM บนคอมพิวเตอร์ของนิสิตเอง เมื่อดาวน์โหลดเสร็จแล้วจะใช้งานได้โดยไม่ต้องต่ออินเทอร์เน็ต โมเดลขนาดเล็กที่รันบนเครื่องทำงานช้ากว่าและผิดพลาดบ่อยกว่าโมเดลในตัวเลือก A และ B

1. ติดตั้ง [Ollama](https://ollama.com/download) แล้วเปิดโปรแกรม ต้องเปิด Ollama ไว้ตลอดเวลาที่ใช้ agent

2. ดาวน์โหลดโมเดล (4.7 GB) แล้วตรวจว่าใช้งานได้:

   ```
   ollama pull qwen2.5-coder:7b
   ollama run qwen2.5-coder:7b "Say hi"
   ```

3. เลือกผู้ให้บริการและโมเดล

   Mac:

   ```
   export LLM_PROVIDER="ollama"
   export OLLAMA_MODEL="qwen2.5-coder:7b"
   ```

   Windows:

   ```
   $env:LLM_PROVIDER = "ollama"
   $env:OLLAMA_MODEL = "qwen2.5-coder:7b"
   ```

ถ้าเครื่องทำงานช้าเกินไป ให้ลอง `qwen2.5-coder:3b` (1.9 GB) ซึ่งแม่นยำน้อยกว่า

## ขั้นที่ 2: หาคำสั่งเรียก tool (TODO 1)

เปิด `coding_agent.py` แล้วอ่านตั้งแต่ต้นจนจบ จากนั้นเขียน `extract_tool_invocations` ให้เสร็จ แต่ละ TODO มีคำใบ้ทีละขั้นอยู่ในโค้ด (เป็นภาษาอังกฤษ)

เมื่อต้องการตรวจงาน ให้เปิด `python3` ในโฟลเดอร์ของ repository แล้วพิมพ์:

```python
from coding_agent import extract_tool_invocations
extract_tool_invocations('tool: read_file({"filename": "hello.py"})')
extract_tool_invocations('Hello!')
extract_tool_invocations('tool: read_file(oops')
```

ผลที่ควรเห็น:

```
[('read_file', {'filename': 'hello.py'})]
[]
[]
```

พิมพ์ `exit()` เพื่อออกจาก Python ถ้าแก้โค้ด ต้องเปิด Python ใหม่ก่อนตรวจอีกครั้ง

## ขั้นที่ 3: เขียนลูปของ agent (TODO 2)

1. เขียนลูปด้านในของ `run_coding_agent_loop` ให้เสร็จ
2. สร้างโฟลเดอร์สำหรับฝึก ซึ่งมีไฟล์ที่พิมพ์ผิดอยู่ 1 ไฟล์ Agent จะแก้ไฟล์โดยไม่ถามก่อน ดังนั้น**ต้องรัน agent ในโฟลเดอร์นี้เสมอ**

   Mac:

   ```
   mkdir practice
   cd practice
   echo "pritn('hi')" > hello.py
   ```

   Windows:

   ```
   mkdir practice
   cd practice
   Set-Content -Encoding ascii hello.py "pritn('hi')"
   ```

3. เปิด agent จากโฟลเดอร์ `practice`:

   ```
   python3 ../coding_agent.py
   ```

4. เมื่อเห็น `You:` ให้ถามว่า `What is in hello.py?`

Agent ควรเรียก `read_file` แล้วจึงตอบ ถ้าเกิด error ก่อนที่ agent จะตอบ ให้ตรวจการตั้งค่าในขั้นที่ 1 กด Ctrl+C ตอนที่เห็น `You:` เพื่อออกจากโปรแกรม

## ขั้นที่ 4: ให้ agent แก้ไขไฟล์ (TODO 3)

1. เขียน `edit_file_tool` ให้เสร็จ
2. เปิด agent ใหม่จากโฟลเดอร์ `practice`
3. สั่งว่า `Fix the typo in hello.py`
4. เปิดไฟล์ `hello.py` ตอนนี้ควรเป็น `print('hi')`

นิสิตสร้าง coding agent ที่ใช้งานได้จริงสำเร็จแล้ว

## ขั้นที่ 5: สร้างเกมด้วย agent ของนิสิต

ถึงเวลาใช้ agent ที่นิสิตสร้างขึ้นมาเขียนโปรแกรมใหม่ นั่นคือเกมทายตัวเลข

1. เปิด agent ใหม่จากโฟลเดอร์ `practice`
2. คัดลอก prompt นี้ไปวางเมื่อเห็น `You:`

   ```
   I want to create a game. It's a number guessing game. A number between 1 and 100 is randomly chosen. Then, let the user guess. After each guess, the program tells the user whether the guess is correct (stop), too low (continue), or too high (continue). Show me the plan to write this program in Python.
   ```

3. อ่านแผนที่ agent เสนอ ถ้าต้องการให้ต่างจากนี้ ให้บอก agent ว่าต้องแก้อะไร การขอดูแผนก่อนช่วยให้เห็นข้อผิดพลาดก่อนที่จะเริ่มเขียนโค้ด
4. เมื่อพอใจกับแผนแล้ว ให้สั่ง agent เขียนโปรแกรม:

   ```
   The plan looks good. Write the program in guess.py
   ```

   Agent ควรเรียก `edit_file` เพื่อสร้างไฟล์ `guess.py` ถ้า agent แค่แสดงโค้ดให้ดู ให้สั่งให้บันทึกโค้ดลงใน `guess.py`

5. Agent ของนิสิตไม่มี tool สำหรับรันโปรแกรม นิสิตจึงต้องทดสอบเกมเอง กด Ctrl+C เพื่อออกจาก agent แล้วลองเล่น:

   ```
   python3 guess.py
   ```

   ตรวจว่าเกมบอกเมื่อทายต่ำไปหรือสูงไป และหยุดเมื่อทายถูก

6. ถ้ามีอะไรผิด ให้เปิด agent ใหม่ สั่งให้อ่าน `guess.py` แล้วอธิบายปัญหาที่พบ

นิสิตจะส่งเกมนี้หลังจากเพิ่มความสามารถอีกหนึ่งอย่างในขั้นที่ 6

## ขั้นที่ 6: เพิ่มความสามารถด้วย agent ของนิสิต

โปรเจกต์จริงมักต้องแก้ไขต่อหลังจากเวอร์ชันแรก ให้ใช้ agent เพิ่มความสามารถให้เกม โดยให้เกมถามชื่อผู้เล่นและแสดงชื่อนั้น

1. เปิด agent ใหม่จากโฟลเดอร์ `practice` Agent จำสิ่งที่คุยกันในครั้งก่อนไม่ได้ จึงต้องบอกใน prompt ว่าให้อ่านไฟล์ใด
2. วาง prompt นี้เมื่อเห็น `You:`

   ```
   Read guess.py. Then change it to ask for the player's name at the start, and show the name in the message when the player wins.
   ```

   Agent ควรเรียก `read_file` ก่อน แล้วจึงเรียก `edit_file` เพื่อแก้เฉพาะส่วนที่จำเป็น

3. กด Ctrl+C เพื่อออกจาก agent แล้วเล่นเกมอีกครั้ง:

   ```
   python3 guess.py
   ```

   ตรวจว่าเกมถามชื่อ แสดงชื่อเมื่อทายถูก และส่วนอื่นยังทำงานเหมือนเดิม

4. ถ้ามีอะไรผิด ให้เปิด agent ใหม่แล้วสั่งให้แก้ปัญหานั้น

ก่อนส่งงาน ให้ตรวจเกมตามรายการใน[การให้คะแนน](#การให้คะแนน)

## ขั้นที่ 7: ส่งงาน

1. เขียน `answer.md` ให้ครบ โดยอธิบายด้วยคำพูดของตัวเองว่า Claude Code ฉบับของนิสิตทำงานอย่างไร เขียนเพียงย่อหน้าเดียวก็พอ ถ้าอธิบายละเอียด และบอกด้วยว่าใช้ตัวช่วยอะไรบ้าง
2. กลับไปที่โฟลเดอร์ของ repository แล้วคัดลอกเกมมาไว้ที่นี่ Git ไม่นำโฟลเดอร์ `practice` ขึ้นไปด้วย ถ้าทิ้งเกมไว้ในนั้นจะถือว่าไม่ได้ส่ง:

   ```
   cd ..
   cp practice/guess.py guess.py
   ```

   ถ้าแก้เกมภายหลัง ให้คัดลอกใหม่อีกครั้ง

3. Commit และ push:

   ```
   git add coding_agent.py guess.py answer.md
   git commit -m "Complete the lab"
   git push
   ```

4. เปิด fork ของนิสิตบน GitHub แล้วตรวจว่ามี `coding_agent.py`, `guess.py` และ `answer.md` อยู่ครบ
5. ส่ง URL ของ fork ของนิสิตใน MyCourseVille ซึ่งมีหน้าตาแบบนี้ `https://github.com/YOUR_USERNAME/ai4swcon-building-claude-code`

## การให้คะแนน

แล็บนี้มีคะแนนเต็ม 10 คะแนน แบ่งเป็นคำตอบ 5 คะแนน และเกม 5 คะแนน

| คำตอบใน `answer.md` | คะแนน |
|---|---:|
| ดีและละเอียด | 5 |
| สั้น ไม่มีคำอธิบายโดยละเอียด | 2.5 |
| ไม่มีคำตอบ | 0 |

| เกมใน `guess.py` | คะแนน |
|---|---:|
| ทำงานได้และทำครบทุกข้อในรายการด้านล่าง | 5 |
| รันได้ แต่มีบางข้อในรายการขาดหายหรือไม่ถูกต้อง | 2.5 |
| ไม่มีไฟล์ หรือรันไม่ได้ | 0 |

เกมต้องรันได้ด้วยคำสั่ง `python3 guess.py` และทำสิ่งต่อไปนี้ครบทุกข้อ:

- ถามชื่อผู้เล่นตอนเริ่มเกม
- สุ่มตัวเลขระหว่าง 1 ถึง 100
- ให้ผู้เล่นทาย และบอกทุกครั้งว่าทายต่ำไป สูงไป หรือถูกต้อง
- ให้ทายต่อเมื่อทายผิด และหยุดเมื่อทายถูก
- แสดงชื่อผู้เล่นเมื่อผู้เล่นชนะ

## ถ้าติดปัญหา

ลองทำแต่ละ TODO ด้วยตัวเองก่อน อ่านคำใบ้อีกครั้ง พิมพ์ค่าของตัวแปรออกมาดู และถามผู้สอนหรือเพื่อนเรื่องแนวคิดทั่วไปได้

ถ้าไปต่อไม่ได้จริง ๆ ให้ดู[เฉลย](solution/coding_agent.py) ตามวิธีนี้:

1. ดูเฉพาะ TODO ที่ติดอยู่
2. ปิดไฟล์ แล้วเขียนโค้ดด้วยตัวเอง
3. ตรวจว่าตัวเองอธิบายได้ว่าโค้ดแต่ละบรรทัดทำอะไร
4. ระบุใน `answer.md` ว่าใช้เฉลยกับ TODO ข้อใดบ้าง

โค้ดของนิสิตไม่จำเป็นต้องเหมือนเฉลย เพราะเขียนให้ถูกต้องได้หลายวิธี

## การแก้ปัญหา

| ปัญหา | วิธีแก้ |
|---|---|
| `OMP error 502` และมี `403` ในข้อความ | เชื่อมต่อเครือข่ายหรือ VPN ของมหาวิทยาลัย แล้วลองใหม่ |
| หาคำสั่ง `omp` ไม่พบ | เปิด terminal ใหม่ ถ้ายังไม่ได้ ให้ทำขั้นตอนการติดตั้งในคู่มือติดตั้ง OMP อีกครั้ง |
| `Unknown LLM_PROVIDER` | ตั้งค่า `LLM_PROVIDER` เป็น `omp`, `openai` หรือ `ollama` |
| Agent ใช้ LLM ผิดตัว | อาจเป็นเพราะเปิด terminal ใหม่ ให้ตั้งค่าตัวแปรในขั้นที่ 1 อีกครั้ง |
| `OPENAI_API_KEY is not set` หรือ `openai error 401` | ตั้งค่า `OPENAI_API_KEY` อีกครั้ง และตรวจว่าคัดลอก key มาครบ |
| `openai error 429` | บัญชีไม่มีเครดิตสำหรับ API หรือส่งคำขอมากเกินไป อ่านข้อความ error แล้วตรวจเครดิตหรือรอสักครู่ |
| Mac: `CERTIFICATE_VERIFY_FAILED` | เปิดโฟลเดอร์ Python ใน Applications แล้วรัน `Install Certificates.command` |
| `Cannot connect to http://localhost:11434` | Ollama ไม่ได้ทำงานอยู่ ให้เปิดโปรแกรม Ollama แล้วลองใหม่ |
| `ollama error 404` | ดาวน์โหลดโมเดลด้วย `ollama pull` และตรวจว่า `OLLAMA_MODEL` เป็นชื่อเดียวกัน |
| Ollama: agent ตอบโดยไม่ใช้ tool | โมเดลขนาดเล็กไม่ได้ทำตามรูปแบบทุกครั้ง ให้ถามใหม่ เปิด agent ใหม่ หรือใช้โมเดลที่ใหญ่ขึ้น |
| `NotImplementedError: TODO ...` | โปรแกรมทำงานมาถึงส่วนที่นิสิตยังไม่ได้เขียน |
| Windows: หาคำสั่ง `python` ไม่พบ หรือเปิด Microsoft Store ขึ้นมา | ติดตั้ง Python จาก [python.org](https://www.python.org/downloads/) โดยเลือก "Add python.exe to PATH" แล้วเปิดหน้าต่าง PowerShell ใหม่ |
| Windows: เกิด `UnicodeDecodeError` เมื่อ agent อ่าน `hello.py` | ไฟล์ถูกบันทึกด้วย encoding ที่ไม่ถูกต้อง ให้สร้างไฟล์ใหม่ด้วยคำสั่ง `Set-Content` ในขั้นที่ 3 |

## อยากทำต่อ?

ส่วนนี้ไม่บังคับ

- สั่งให้ agent อ่านไฟล์ที่ไม่มีอยู่จริง โปรแกรมจะหยุดทำงานเพราะเกิด error ลองเปลี่ยนให้ส่ง error กลับไปให้ LLM เป็น `tool_result` แทน แล้วดูว่า LLM ตอบสนองอย่างไร
- ให้โปรแกรมขออนุญาตผู้ใช้ก่อนที่ `edit_file` จะแก้ไขไฟล์
- เพิ่ม tool ชื่อ `run_command` ที่ขออนุญาตก่อนรันคำสั่ง

## กฎ

- **ทำงานคนเดียว** คุยกันเรื่องแนวคิดทั่วไปได้ แต่ห้ามแบ่งปัน คัดลอก หรือเผยแพร่คำตอบต่อสาธารณะ การส่ง fork ของตัวเองไม่ถือว่าผิดกฎ
- **ใช้ AI ได้ แต่ต้องบอกว่าใช้อย่างไร** ตรวจสอบและทดสอบโค้ดที่ AI ให้มา และต้องอธิบายโค้ดนั้นได้

ดูนโยบายทั้งหมดได้ในประมวลรายวิชา (course syllabus)

## เกี่ยวกับแล็บนี้

| | |
|---|---|
| วิชา | 2110508 ปัญญาประดิษฐ์และเครื่องมือเพื่อการสร้างซอฟต์แวร์ (Artificial Intelligence and Tools for Software Construction) |
| ภาคการศึกษา | ภาคปลาย ปีการศึกษา 2569 |
| ภาควิชา | วิศวกรรมคอมพิวเตอร์ คณะวิศวกรรมศาสตร์ จุฬาลงกรณ์มหาวิทยาลัย |
| ผู้สอน | อ. ดร.ชัยยงค์ รักขิตเวชสกุล |
| หัวข้อที่เกี่ยวข้อง | สัปดาห์ที่ 1: AI สำหรับการสร้างซอฟต์แวร์ (LLM สร้างโค้ดอย่างไร และ CLI agent) |
| ผลลัพธ์การเรียนรู้ | CLO1: อธิบายแนวคิดของเครื่องมือและเทคนิค AI สำหรับการสร้างซอฟต์แวร์ |

ดัดแปลงจากตัวอย่างสัปดาห์ที่ 1 ของ [The Modern Software Developer](https://themodernsoftware.dev/)
