#!/usr/bin/env python3
"""Copia il gioco in www/ (tutti i file della pagina)."""
import pathlib,shutil
q=pathlib.Path(__file__).parent
out=q/'www'
if out.exists(): shutil.rmtree(out)
out.mkdir()
for f in ['index.html']:
    shutil.copy(q/f,out/f)
    print('www/'+f,(q/f).stat().st_size,'byte')
