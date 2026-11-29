from pathlib import Path
from io import BytesIO
from PIL import Image, ImageOps, ImageDraw, ImageFont
from reportlab.pdfgen import canvas
from reportlab.lib.colors import HexColor
from reportlab.lib.utils import ImageReader
from reportlab.pdfbase.pdfmetrics import stringWidth

ROOT = Path(__file__).resolve().parent
FRAMES = ROOT / 'frames'
PDF = ROOT / 'moonlit-silver-v2-approval-guide.pdf'
BOARD = ROOT / 'moonlit-silver-v2-storyboard.png'
MARKDOWN = ROOT / 'APPROVAL_GUIDE.md'
W, H = 595.28, 841.89
NAVY = HexColor('#08172E')
MID = HexColor('#153556')
PAPER = HexColor('#F8FAFB')
ICE = HexColor('#EAF0F5')
INK = HexColor('#17283A')
BLUE = HexColor('#335A79')
SILVER = HexColor('#C5D9E8')
WHITE = HexColor('#FFFFFF')

SHOTS = [
  dict(n='01', name='HORSE', piece='Sapphire brow ornament', pattern='JEWELLERY  →  ANIMAL', first='01_horse_first.png', last='01_horse_last.png',
       first_prompt='Luxury product macro, 16:9. A single slim silver filigree brow ornament with one oval royal-blue sapphire rests across midnight-blue velvet on a low dark stone plinth. Center the jewel; show the thin curved metal band and fine texture. Cool controlled spotlight, soft navy shadows, no animal, no text, no logo.',
       last_prompt='Using the product image and black horse portrait as references, show the same black horse wearing the exact curved silver brow ornament and one oval blue sapphire above its eyes. Three-quarter head and upper-shoulder portrait facing right in the same midnight-blue studio. Keep the filigree and gemstone design consistent, physically plausible, with no other jewellery or text.',
       first_desc='A product-only macro of the silver brow ornament on midnight-blue velvet. The oval sapphire is the hero.',
       last_desc='A three-quarter portrait of the black horse wearing the same ornament above its eyes.',
       move='Start on the isolated silver piece, then reveal the black horse wearing it. Hold the sapphire design and scale. If a single generated move morphs the metal, use a clean cut from product macro to horse portrait with a matched glint.',
       risk='Product-to-animal interpolation may alter the ornament. Confirm the same sapphire, filigree and band in both frames.'),
  dict(n='02', name='HARE', piece='Moonstone pendant', pattern='ANIMAL  →  JEWELLERY DETAIL', first='02_hare_first.png', last='02_hare_last.png',
       first_prompt='Editorial animal portrait, 16:9. A silver-brown hare with long upright ears wears a very fine silver chain and a small white-blue teardrop moonstone pendant on its chest. Three-quarter pose, head and upper body visible, midnight-blue studio, cool rim light, natural fur, restrained jewellery, no text or logo.',
       last_prompt='Edit the hare portrait into a low oblique macro of the same fine silver chain and small white-blue teardrop moonstone against the same hare\'s chest fur. Keep a little lower muzzle in frame for context. Preserve the necklace design, stone size, fur color and studio light; focus sharply on the pendant, no new jewellery.',
       first_desc='The hare is seen in a calm three-quarter portrait with its fine silver chain and small moonstone.',
       last_desc='The camera pushes in to a low oblique macro of that same pendant against the hare’s fur.',
       move='One gentle camera push from the hare’s portrait to the teardrop moonstone pendant. Keep the animal still except for natural breathing; the chain and stone remain attached and unchanged. End on a crisp pendant detail.',
       risk='Keep the moonstone small and teardrop shaped; the model should not turn it into a new necklace.'),
  dict(n='03', name='STAG', piece='Sapphire forehead ornament', pattern='WIDE PROFILE  →  CLOSER FRONT', first='03_stag_first.png', last='03_stag_last.png',
       first_prompt='Wide 16:9 side-profile portrait of a grey-brown stag wearing a restrained silver forehead ornament with one deep-blue sapphire between its antlers. Upper body and both complete antlers visible; stag faces right in a midnight-blue studio with cool rim light. Natural coat, calm stance, no text or logo.',
       last_prompt='Edit the same stag into a closer three-quarter frontal portrait. Keep both antlers and their branches, the exact silver forehead ornament and the same oval blue sapphire. Move the camera around the animal and closer; keep its coat, midnight-blue studio and cool light consistent. No added jewellery or text.',
       first_desc='A wider side-profile view shows the stag’s upper body, both antlers and the sapphire ornament.',
       last_desc='A closer three-quarter frontal portrait keeps both antlers visible and centers the jewel.',
       move='Arc the camera slightly from a wide side profile toward a closer frontal portrait. The stag barely turns. Keep both antlers, the silver ornament and sapphire structurally stable; no cuts or new jewellery.',
       risk='The antler silhouettes differ between generated stills. Inspect and refine the pair before animation if continuity is strict.'),
  dict(n='04', name='WOLF', piece='Silver sapphire collar', pattern='JEWELLERY DETAIL  →  ANIMAL', first='04_wolf_first.png', last='04_wolf_last.png',
       first_prompt='Extreme 16:9 macro of a grey wolf already wearing a slim twisted silver collar with one small oval dark-blue sapphire clasp. Frame the clasp and grey fur from a low oblique angle; a little jaw or shoulder gives animal context. Midnight-blue studio, cool rim light, realistic metal and fur, no added stones or text.',
       last_prompt='Pull back from the collar macro to a three-quarter profile portrait of the same grey wolf wearing the same slim twisted silver collar and small oval blue sapphire clasp. Show head and upper body looking slightly right. Preserve coat color, collar thickness and clasp position in the same midnight-blue studio; no other jewellery or text.',
       first_desc='Start tight on the blue sapphire clasp and twisted silver collar already on grey fur.',
       last_desc='Pull back and shift to a three-quarter profile of the wolf wearing that collar.',
       move='Begin at a low oblique macro of the clasp on the wolf’s neck, then pull back to reveal the wolf’s full head and upper body. Keep the braided silver collar and blue clasp fixed on the neck; natural breathing only.',
       risk='Watch for collar thickness and clasp size changing during the pullback.'),
]

def pf(size, bold=False):
    candidates = (
        ['C:/Windows/Fonts/arialbd.ttf', '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf']
        if bold else
        ['C:/Windows/Fonts/arial.ttf', '/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf']
    )
    for candidate in candidates:
        if Path(candidate).exists():
            return ImageFont.truetype(candidate, size)
    return ImageFont.load_default()

def draw_board():
    bw, bh = 1200, 1910
    im = Image.new('RGB', (bw, bh), '#08172E')
    d = ImageDraw.Draw(im)
    d.text((42, 32), 'MOONLIT SILVER  /  REVISED FRAME PAIRS', font=pf(40, True), fill='white')
    d.text((42, 88), 'Four different presentation moves • concept frames for approval', font=pf(23), fill='#C5D9E8')
    for i, shot in enumerate(SHOTS):
        y = 150 + i * 432
        d.rounded_rectangle((25,y,1175,y+407),radius=18,fill='#132D49')
        d.text((46,y+24), f"{shot['n']}  {shot['name']}  /  {shot['pattern']}",font=pf(28,True),fill='white')
        d.text((46,y+64),shot['piece'],font=pf(19),fill='#C5D9E8')
        for j,key in enumerate(('first','last')):
            x=45+j*570
            with Image.open(FRAMES/shot[key]) as source:
                frame=ImageOps.fit(source.convert('RGB'),(540,304),method=Image.Resampling.LANCZOS)
            im.paste(frame,(x,y+91))
            d.text((x+8,y+365),'FIRST FRAME' if j==0 else 'LAST FRAME',font=pf(18,True),fill='white')
    im.save(BOARD,optimize=True)

def write_markdown():
    parts = [
        '# Moonlit Silver — editable guide mirror',
        '',
        '**Status:** Image and guide approval draft. No videos have been generated from these revised frames. The native [visual Google Doc](https://docs.google.com/document/d/1kKFhw_YgMuJzsx_JbwF2WS7QaN0Uy7GnWmeNgFDHygs/edit?usp=drivesdk) is the user-facing editable copy. Three MAGI-2 generation attempts failed before video creation and charged zero Sparks. Mirror any substantive edits here for collaborators without Google access.',
        '',
        '## What the reference reel teaches',
        '',
        'The [VISYN animal jewellery reel](https://www.instagram.com/visyn.ai/reel/DVyws2VD_Rd/) keeps a simple teaching layout while varying the transition. In the supplied panther screenshot, the jewel appears before the animal wearing it. In the peacock screenshot, the animal appears before a pendant close-up. Other sampled shots vary scale and camera angle and end with a collection scene. Use that grammar without copying the brand, animals or jewellery designs.',
        '',
        '## Campaign art direction',
        '',
        'Four original animal jewellery stories in a midnight-blue studio with cool rim light, restrained silver pieces and identifiable gemstones. Keep the jewellery stable within each pair. Vary the shot direction across the series.',
        '',
        '![Four presentation moves](moonlit-silver-v2-storyboard.png)',
        '',
    ]
    for shot in SHOTS:
        parts.extend([
            f"## {shot['n']}. {shot['name'].title()} — {shot['piece']}",
            '',
            f"**Presentation move:** {shot['pattern'].replace('→','to')}",
            '',
            f"![{shot['name'].title()} first frame](frames/{shot['first']})",
            '',
            f"![{shot['name'].title()} last frame](frames/{shot['last']})",
            '',
            f"**First frame:** {shot['first_desc']}",
            '',
            f"**Last frame:** {shot['last_desc']}",
            '',
            '### First frame prompt',
            '',
            shot['first_prompt'],
            '',
            '### Last frame prompt or edit',
            '',
            shot['last_prompt'],
            '',
            '### Proposed motion direction',
            '',
            shot['move'],
            '',
            f"**Continuity check:** {shot['risk']}",
            '',
        ])
    parts.extend([
        '## Collection ending and iZop path',
        '',
        '![Moonlit Silver ensemble concept](frames/05_ensemble.png)',
        '',
        'The closing image collects the four jewellery stories. The proposed reel asks viewers to comment **MOONLIT** for the frame pairs, prompts and verified settings. The guide should help them make one first shot in iZop before inviting them to build a full series.',
        '',
        '**Create your first video with iZop AI:** Start a 30-day Starter trial and get $4.50 in credits. [Sign up at izop.ai](https://www.izop.ai/). This call to action appears in the footer of every page of the visual Google Doc and PDF.',
        '',
        '## Approval gate',
        '',
        'Review the eight frames, four camera moves and ensemble first. After the user approves the images and Google Doc, test one video, inspect continuity, then make the remaining clips. Update the guide with the actual model, settings, costs and prompts used. Do not present proposed settings as tested.',
        '',
    ])
    MARKDOWN.write_text('\n'.join(parts),encoding='utf-8')

c=canvas.Canvas(str(PDF),pagesize=(W,H))
c.setTitle('Moonlit Silver — revised image and PDF approval guide')
c.setAuthor('iZop AI')

def txt(x,y,s,size=10,bold=False,color=INK):
    c.setFont('Helvetica-Bold' if bold else 'Helvetica',size)
    c.setFillColor(color)
    c.drawString(x,y,s)

def wrap(s,width,size=10,bold=False):
    font='Helvetica-Bold' if bold else 'Helvetica'
    lines=[]; line=''
    for word in s.replace('’',"'").split():
        trial=(line+' '+word).strip()
        if line and stringWidth(trial,font,size)>width:
            lines.append(line);line=word
        else: line=trial
    if line: lines.append(line)
    return lines

def para(x,y,s,width,size=10,leading=15,bold=False,color=INK):
    for line in wrap(s,width,size,bold):
        txt(x,y,line,size,bold,color);y-=leading
    return y

def bg(color):
    c.setFillColor(color);c.rect(0,0,W,H,fill=1,stroke=0)

def picture(filename,x,y,w,h):
    with Image.open(FRAMES/filename) as source:
        frame = source.convert('RGB')
        frame.thumbnail((1600,900),Image.Resampling.LANCZOS)
        data = BytesIO()
        frame.save(data,format='JPEG',quality=88,optimize=True)
        data.seek(0)
        c.drawImage(ImageReader(data),x,y,w,h)

def header(kicker,title,page):
    bg(PAPER)
    c.setFillColor(NAVY);c.rect(0,H-120,W,120,fill=1,stroke=0)
    txt(38,H-39,kicker.upper(),9,True,SILVER)
    txt(38,H-83,title,24,True,WHITE)
    c.setStrokeColor(SILVER);c.line(38,49,W-38,49)
    footer_cta(BLUE)
    txt(W-60,31,f'{page:02}',8,False,BLUE)

def footer_cta(color):
    txt(38,31,'Create your first video with iZop AI',8,True,color)
    txt(38,19,'30-day Starter trial + $4.50 in credits  /  Sign up at izop.ai',8,False,color)
    c.linkURL('https://www.izop.ai/',(38,17,430,42),relative=0)

def panel(x,y,w,h,title,body):
    c.setFillColor(ICE);c.roundRect(x,y,w,h,9,fill=1,stroke=0)
    txt(x+15,y+h-24,title.upper(),8,True,BLUE)
    para(x+15,y+h-43,body,w-30,9.5,14)

# 1 Cover
bg(NAVY)
txt(42,H-69,'REVISED CAMPAIGN CONCEPT  /  FOR APPROVAL',9,True,SILVER)
txt(42,H-145,'MOONLIT',41,True,WHITE)
txt(42,H-192,'SILVER',41,True,WHITE)
txt(42,H-224,'A varied animal jewellery reveal series',13,False,SILVER)
picture('05_ensemble.png',42,277,W-84,287)
c.setFillColor(MID);c.roundRect(42,167,W-84,77,10,fill=1,stroke=0)
txt(60,215,'Product reveal  /  pendant push-in  /  angle change  /  pullback',10,True,WHITE)
txt(60,192,'Four visual moves using one coherent midnight-blue art direction.',10,False,SILVER)
txt(42,95,'IMAGES AND GUIDE ONLY — NO V2 VIDEO GENERATED',9,True,SILVER)
txt(42,68,'Review the frame pairs before spending on motion generation.',9,False,SILVER)
footer_cta(SILVER)
c.showPage()

# 2 Source analysis
header('Reference analysis','What the jewellery reel actually does',2)
para(39,675,'I inspected the reel at multiple points across its 43.5-second runtime and compared the two supplied screenshots. Its teaching layout stays consistent, but the visual transition changes from shot to shot.',W-78,11,16)
items=[
('01','Product before animal','The supplied panther screenshot starts on a jewellery close-up and ends on the animal wearing it.'),
('02','Animal before product detail','The peacock appears wide first, then the shot pushes in to its pendant. Other animals use similar detail reveals from different angles.'),
('03','Different camera paths','A wide-to-close push, an oblique detail, a side-to-front change and a pullback make the series feel varied.'),
('04','Ensemble ending','A group image gathers the collection before the closing transition and comment-for-guide call to action.')]
y=561
for n,title,body in items:
    c.setFillColor(ICE);c.roundRect(39,y-82,W-78,90,8,fill=1,stroke=0)
    txt(56,y-18,n,18,True,BLUE)
    txt(103,y-16,title,12,True,INK)
    para(103,y-37,body,W-165,9.5,13)
    y-=104
txt(39,111,'Design rule for this campaign',11,True,BLUE)
para(39,91,'Keep the fixed instructional layout, but let each pair show a distinct presentation move. The first and last frames can differ in subject scale and camera angle; the jewellery identity must stay stable.',W-78,9.5,13)
c.showPage()

# 3-6 shot pages
for page,shot in enumerate(SHOTS,3):
    header(f"Shot {shot['n']} of 04",f"{shot['name'].title()}  /  {shot['piece']}",page)
    txt(39,689,'FIRST FRAME',8,True,BLUE);txt(304,689,'LAST FRAME',8,True,BLUE)
    picture(shot['first'],39,522,252,142);picture(shot['last'],304,522,252,142)
    txt(39,488,shot['pattern'].replace('→','TO'),12,True,BLUE)
    panel(39,360,W-78,108,'What the two images show',shot['first_desc']+' '+shot['last_desc'])
    panel(39,221,W-78,128,'Proposed motion direction',shot['move'])
    panel(39,112,W-78,92,'Continuity check',shot['risk'])
    txt(39,82,'Concept frames: video model, duration and cost will be selected after image approval.',8,False,BLUE)
    c.showPage()

# 7-10 copyable prompt cards
for page,shot in enumerate(SHOTS,7):
    header(f"Prompt card {shot['n']} of 04",f"{shot['name'].title()}  /  build the frame pair",page)
    picture(shot['first'],39,575,252,142);picture(shot['last'],304,575,252,142)
    panel(39,400,W-78,156,'First frame prompt',shot['first_prompt'])
    panel(39,222,W-78,160,'Last frame prompt or edit',shot['last_prompt'])
    panel(39,100,W-78,105,'Proposed video direction',shot['move'])
    txt(39,74,'Use the shown images as references where the prompt says same or edit.',8,False,BLUE)
    c.showPage()

# 11 closing concept
header('Collection ending','Make the guide lead to a first result',11)
picture('05_ensemble.png',39,379,W-78,269)
txt(39,339,'The closing image collects the four jewellery stories.',14,True,INK)
para(39,313,'The reel would end with this ensemble and invite viewers to comment MOONLIT for the frame pairs, prompts and settings. The delivery guide should then help them create one first shot in iZop before asking them to make a full series.',W-78,10.5,16)
c.setFillColor(NAVY);c.roundRect(39,176,W-78,96,10,fill=1,stroke=0)
txt(57,236,'APPROVAL GATE',13,True,WHITE)
para(57,213,'Review the eight frames, four camera paths and ensemble. After approval: test one video, inspect continuity, then produce the remaining clips and replace proposed settings with verified ones.',W-114,9.5,14,color=SILVER)
txt(39,124,'Current status: image storyboard and PDF concept are ready for review.',9,True,BLUE)
c.showPage()
c.save()
draw_board()
write_markdown()
print(PDF)
print(BOARD)
print(MARKDOWN)
