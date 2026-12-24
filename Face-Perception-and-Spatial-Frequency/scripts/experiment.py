"""Run with PsychoPy Standalone. Saves each trial immediately."""
from pathlib import Path
import csv,random
ROOT=Path(__file__).resolve().parents[1]
def schedule(seed=509):
    trials=[(kind,f,i) for kind in ('app','sha') for f in (9,19)
            for i in range(9,100,10) for repeat in range(10)]
    random.Random(seed).shuffle(trials)
    return trials
def path(kind,f,i):
    return ROOT/'stimulus'/kind/f'f_{f}'/f'{i}.png'
def run():
    from psychopy import visual,core,event
    output=ROOT/'data'/'bonus_raw.csv'
    if output.exists():raise FileExistsError('Archive the previous session before starting again.')
    win=visual.Window(fullscr=True,units='height',color='black')
    def message(text):
        visual.TextStim(win,text=text,height=.035,wrapWidth=1.1).draw()
        win.flip()
        if event.waitKeys(keyList=['space','escape'])[0]=='escape':raise KeyboardInterrupt
    try:
        message('Which reference looks more like the middle face?\nA = left (Face 1)     L = right (Face 2)\nUse the references on each trial. Respond accurately.\nSpace to begin. Escape to stop.')
        with output.open('x',newline='') as file:
            writer=csv.writer(file)
            writer.writerow(['trial','kind','feature','image','key','rt'])
            for j,(kind,f,i) in enumerate(schedule(),1):
                if j>1 and (j-1)%50==0:message(f'{j-1} / 400 complete. Rest, then press Space.')
                images=[visual.ImageStim(win,image=str(path(kind,f,k)),size=.28,pos=(x,0)) for k,x in [(0,-.36),(i,0),(99,.36)]]
                visual.TextStim(win,text='+',height=.05).draw()
                win.flip();core.wait(.35)
                for im in images:im.draw()
                visual.TextStim(win,text='A                     Target                     L',height=.032,pos=(0,-.2)).draw()
                clock=core.Clock()
                win.callOnFlip(clock.reset);win.flip()
                key,rt=event.waitKeys(keyList=['a','l','escape'],timeStamped=clock)[0]
                if key=='escape':break
                writer.writerow([j,kind,f,i,key,rt]);file.flush()
            else:message('Finished. Press Space to close.')
    finally:win.close()
if __name__=='__main__':run()
