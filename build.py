# Joins src/ into one self-contained index.html. Run: python3 build.py
import os
d=os.path.dirname(os.path.abspath(__file__));R=lambda f:open(os.path.join(d,'src',f),encoding='utf-8').read()
JS=['icons.js','engine.js','fx.js','music.js','flatart.js','painted.js','look.js','ui.js','lines.js','talk.js','land.js','end.js']
open(os.path.join(d,'index.html'),'w',encoding='utf-8').write(R('tpl.html').replace('/*FONTS*/',R('fonts.css')).replace('/*JS*/','\n'.join(R(f) for f in JS)))
print('built index.html')
