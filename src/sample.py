"""Made by evals/make_sample.py. Every person and every message here is invented."""

# The demo stands still at this moment, so the waiting times stay the same.
NOW = "2026-03-12T15:00"

CHATS = [
    {"id": "lena", "customer": "Lena Marsh", "about": "Oval table for eight", "messages": [
        {"by": "customer", "at": "2026-03-10T09:12", "text": "Hello! Do you make oval tables, for about eight people?", "kind": "hands over"},
        {"by": "shop", "at": "2026-03-10T09:40", "text": "We do. For eight we suggest 220 x 110 cm. Oak or ash?", "kind": "hands over"},
        {"by": "customer", "at": "2026-03-10T12:05", "text": "Oak please. What would that cost with delivery to Norwich?", "kind": "hands over"},
        {"by": "shop", "at": "2026-03-10T14:30", "text": "Let me ask the driver about Norwich and I'll send you the full price.", "kind": "promises"},
        {"by": "customer", "at": "2026-03-10T14:33", "text": "Great, thanks a lot", "kind": "closes"},
    ]},
    {"id": "omar", "customer": "Omar Reyes", "about": "Bench repair", "messages": [
        {"by": "customer", "at": "2026-03-11T16:20", "text": "One leg of my bench is loose. Do you repair things you didn't make?", "kind": "hands over"},
        {"by": "shop", "at": "2026-03-11T16:45", "text": "Usually yes. Could you send a photo of the joint?", "kind": "hands over"},
        {"by": "customer", "at": "2026-03-11T19:02", "text": "Here it is. You can see the gap on the left side.", "kind": "hands over"},
    ]},
    {"id": "priya", "customer": "Priya Nair", "about": "Desk with a drawer", "messages": [
        {"by": "customer", "at": "2026-03-03T10:15", "text": "Is the walnut desk also possible with a drawer?", "kind": "hands over"},
        {"by": "shop", "at": "2026-03-03T11:00", "text": "Yes, one drawer under the top adds 180.", "kind": "hands over"},
        {"by": "customer", "at": "2026-03-03T11:20", "text": "And how long would it take?", "kind": "hands over"},
        {"by": "shop", "at": "2026-03-03T11:32", "text": "About five weeks. The desk with drawer comes to 1,240 delivered.", "kind": "hands over"},
        {"by": "customer", "at": "2026-03-03T13:48", "text": "Ok, I need to measure the room first. I'll come back to you.", "kind": "promises"},
    ]},
    {"id": "tomas", "customer": "Tomas Lind", "about": "Round table, order 118", "messages": [
        {"by": "shop", "at": "2026-03-09T09:05", "text": "Your table is ready. Would Friday morning suit you for delivery?", "kind": "hands over"},
        {"by": "customer", "at": "2026-03-09T09:50", "text": "Friday morning is perfect", "kind": "hands over"},
        {"by": "shop", "at": "2026-03-09T09:52", "text": "Lovely, see you then!", "kind": "closes"},
    ]},
    {"id": "grace", "customer": "Grace Okoro", "about": "Shelves for an office", "messages": [
        {"by": "customer", "at": "2026-03-12T08:15", "text": "Morning. Can you give me a price for six metres of wall shelves?", "kind": "hands over"},
        {"by": "shop", "at": "2026-03-12T09:20", "text": "Good morning Grace! Yes, I'll work it out and send it before lunch.", "kind": "promises"},
        {"by": "customer", "at": "2026-03-12T13:40", "text": "Hi, did you manage to look at it?", "kind": "hands over"},
    ]},
    {"id": "sven", "customer": "Sven Aho", "about": "Outdoor table", "messages": [
        {"by": "customer", "at": "2026-03-05T17:30", "text": "Which wood would you use for a table that stays outside?", "kind": "hands over"},
        {"by": "shop", "at": "2026-03-06T09:10", "text": "Larch or oak, oiled twice a year. Larch is the cheaper one, 890 for six seats.", "kind": "hands over"},
    ]},
    {"id": "mia", "customer": "Mia Conti", "about": "Two stools", "messages": [
        {"by": "customer", "at": "2026-03-10T15:00", "text": "Are the low stools in stock?", "kind": "hands over"},
        {"by": "shop", "at": "2026-03-10T15:20", "text": "Two left, 95 each. Shall I keep them for you?", "kind": "hands over"},
        {"by": "customer", "at": "2026-03-10T15:26", "text": "Yes please, both. Can I pick them up on Saturday?", "kind": "hands over"},
        {"by": "shop", "at": "2026-03-10T15:31", "text": "Of course, we are open from 9 to 1.", "kind": "closes"},
        {"by": "customer", "at": "2026-03-10T15:32", "text": "Super, see you Saturday", "kind": "closes"},
    ]},
    {"id": "noah", "customer": "Noah Pike", "about": "Kitchen table", "messages": [
        {"by": "customer", "at": "2026-03-09T11:11", "text": "Your ash table is beautiful. Could it be 10 cm shorter?", "kind": "hands over"},
        {"by": "shop", "at": "2026-03-09T11:40", "text": "Yes, any length up to 260 for the same price.", "kind": "hands over"},
        {"by": "customer", "at": "2026-03-09T12:02", "text": "And could you round the corners?", "kind": "hands over"},
        {"by": "shop", "at": "2026-03-10T10:00", "text": "We can. 20 mm or 40 mm radius?", "kind": "hands over"},
        {"by": "customer", "at": "2026-03-10T21:47", "text": "40 mm. My son is two, so the rounder the better!", "kind": "hands over"},
    ]},
    {"id": "ines", "customer": "Ines Moreau", "about": "Bookcase", "messages": [
        {"by": "customer", "at": "2026-03-04T14:05", "text": "Hello, I sent you the drawing of the bookcase by mail.", "kind": "hands over"},
        {"by": "shop", "at": "2026-03-04T15:10", "text": "Got it, it looks good. In birch it would be 1,650.", "kind": "hands over"},
        {"by": "customer", "at": "2026-03-05T08:30", "text": "Thank you, but that is more than we can spend. We will buy one ready made.", "kind": "closes"},
        {"by": "shop", "at": "2026-03-05T08:41", "text": "I understand. Good luck with the new flat!", "kind": "closes"},
    ]},
    {"id": "jonas", "customer": "Jonas Weber", "about": "Meeting table", "messages": [
        {"by": "customer", "at": "2026-03-11T13:00", "text": "We need a meeting table for twelve, by the end of April. Is that realistic?", "kind": "hands over"},
        {"by": "shop", "at": "2026-03-11T13:25", "text": "It is, if we have the go-ahead by the 20th. Do you have the size of the room?", "kind": "hands over"},
        {"by": "customer", "at": "2026-03-11T13:30", "text": "I'm out today, will send you the floor plan tomorrow", "kind": "promises"},
        {"by": "shop", "at": "2026-03-11T13:31", "text": "No rush, thanks", "kind": "closes"},
    ]},
]
