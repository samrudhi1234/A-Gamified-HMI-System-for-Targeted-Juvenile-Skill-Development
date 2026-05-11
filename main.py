import tkinter as tk
from tkinter import ttk, font as tkfont
import random
import time
import json
import os

# ─── UNIFIED BLUE PALETTE ───────────────────────────────────────────────────
C = {
    "bg":        "#020c2e",
    "bg2":       "#061336",
    "bg3":       "#0a1f5c",
    "bg4":       "#0d2878",
    "nav":       "#061336",
    "nav_hl":    "#0d2878",
    "nav_bar":   "#1976d2",
    "b10":       "#e3f2fd",
    "b20":       "#bbdefb",
    "b30":       "#90caf9",
    "b40":       "#64b5f6",
    "b50":       "#42a5f5",
    "b60":       "#2196f3",
    "b70":       "#1e88e5",
    "b80":       "#1976d2",
    "b90":       "#1565c0",
    "b100":      "#0d47a1",
    "gold":      "#ffd54f",
    "amber":     "#ffb300",
    "gold_dim":  "#f9a825",
    "correct":   "#4caf50",
    "correct_lt":"#81c784",
    "wrong":     "#ef5350",
    "wrong_lt":  "#ef9a9a",
    "neutral":   "#546e7a",
    "warn":      "#ff9800",
    "text":      "#e3f2fd",
    "subtext":   "#90caf9",
    "dim":       "#64b5f6",
    "muted":     "#1976d2",
    "white":     "#ffffff",
    "det_d":     "#061336",
    "det_m":     "#0d2878",
    "det_l":     "#1565c0",
    "det_g":     "#64b5f6",
    "sto_d":     "#061336",
    "sto_m":     "#0a1f5c",
    "sto_l":     "#1976d2",
    "sto_g":     "#90caf9",
    "bld_d":     "#061336",
    "bld_m":     "#0d2878",
    "bld_l":     "#1e88e5",
    "bld_g":     "#bbdefb",
    "emo_d":     "#061336",
    "emo_m":     "#0a1f5c",
    "emo_l":     "#2196f3",
    "emo_g":     "#90caf9",
    "tri_d":     "#061336",
    "tri_m":     "#0d47a1",
    "tri_l":     "#1976d2",
    "tri_g":     "#42a5f5",
    "opt0":      "#0d47a1",
    "opt1":      "#1565c0",
    "opt2":      "#1976d2",
    "opt3":      "#1e88e5",
}

FT = {
    "splash":  ("Segoe UI", 20, "bold"),
    "title":   ("Segoe UI", 13, "bold"),
    "head":    ("Segoe UI", 11, "bold"),
    "sub":     ("Segoe UI", 9, "bold"),
    "body":    ("Segoe UI", 8),
    "bodyb":   ("Segoe UI", 8, "bold"),
    "small":   ("Segoe UI", 7),
    "smallb":  ("Segoe UI", 7, "bold"),
    "tiny":    ("Segoe UI", 7),
    "score":   ("Segoe UI", 16, "bold"),
    "icon_xl": ("Segoe UI Emoji", 28),
    "icon_lg": ("Segoe UI Emoji", 20),
    "icon_md": ("Segoe UI Emoji", 14),
    "icon_sm": ("Segoe UI Emoji", 12),
    "nav":     ("Segoe UI", 8, "bold"),
    "badge":   ("Segoe UI Emoji", 14),
    "timer":   ("Segoe UI", 13, "bold"),
    "num_big": ("Segoe UI", 18, "bold"),
}

SAVE_FILE = "skillquest_save.json"
GAME_SEQUENCE = ["detective", "story", "builder", "emotion", "trivia"]

# ─── LANGUAGE STRINGS ────────────────────────────────────────────────────────
LANG = {
    "en": {
        "app_title":        "SkillQuest",
        "navigate":         "NAVIGATE",
        "nav_dashboard":    "Dashboard",
        "nav_detective":    "Detective",
        "nav_story":        "Story Recap",
        "nav_builder":      "Builder",
        "nav_emotions":     "Emotions",
        "nav_trivia":       "Trivia",
        "nav_progress":     "Progress",
        "lang_btn":         "🇮🇳 हिन्दी",
        "topbar":           lambda lv, xp, b: f"⚡ Lv {lv}   🏆 {xp} XP   🎖 {b} Badges",
        "splash_tagline":   "Learn  •  Play  •  Grow  •  Shine ✨",
        "splash_play":      "  🚀  LET'S PLAY!  ",
        "splash_sub":       "Ages 10–14  •  5 games  •  Earn XP & Badges!",
        "splash_games":     [("🔍","Detective"),("📖","Story"),("🏗️","Builder"),("💛","Emotions"),("🧠","Trivia")],
        "dash_welcome":     "🚀  Welcome, Explorer!",
        "dash_subtitle":    "Train your mind  •  Build your future  •  Earn your glory ✨",
        "dash_total_xp":    "TOTAL XP",
        "dash_stats_head":  "  📊  Your Stats",
        "dash_adventure":   "  🎯  Choose Your Adventure",
        "dash_badges_head": "  🎖  Your Badges",
        "dash_no_badge":    "🎯  Complete games to earn your first badge!",
        "stat_level":       "LEVEL",
        "stat_xp":          "TOTAL XP",
        "stat_badges":      "BADGES",
        "stat_games":       "GAMES",
        "card_best":        "BEST",
        "card_wins":        "WINS",
        "card_plays":       "PLAYS",
        "btn_play":         "▶  PLAY",
        "tag_detective":    "Analyse clues & crack the mystery!",
        "tag_story":        "Read, remember & answer questions!",
        "tag_builder":      "Match the pattern — pixel by pixel!",
        "tag_emotion":      "Identify feelings & build empathy!",
        "tag_trivia":       "8 timed questions — facts & science!",
        "title_detective":  "Digital Detective",
        "title_story":      "Story Recall",
        "title_builder":    "Builder's Challenge",
        "title_emotion":    "Emotion Explorer",
        "title_trivia":     "Brain Trivia",
        "det_banner":       "DIGITAL DETECTIVE",
        "det_case_brief":   "📋 Case Brief",
        "det_time":         "⏱️ Time",
        "det_clues_found":  "🔦 Clues Found",
        "det_reveal_tip":   "💡 Reveal all clues\nbefore accusing!",
        "det_clue_locked":  "  🔒  Clue #{} — Click to investigate!",
        "det_evidence":     "🔦 Evidence Board — Click to investigate each clue!",
        "det_suspects":     "🕵️ Suspects — Who did it?",
        "det_accuse":       "⚖️ ACCUSE",
        "det_clue_toast":   "🔦 Clue #{} revealed! +10 XP",
        "det_win_msg":      "You cracked the case! 🕵️",
        "det_lose_msg":     "Wrong! It was {}!",
        "sto_banner":       "STORY RECALL",
        "sto_read_tip":     "📖 Read this story carefully — then answer questions from memory!",
        "sto_start_btn":    "✅  I've read it! Start Questions →",
        "sto_question":     "Question {} of {}",
        "sto_correct":      "✅ Correct! +20 XP",
        "sto_wrong":        "❌ Correct answer was: {}",
        "sto_win_msg":      "Great memory! 📖",
        "sto_lose_msg":     "Keep practising! 💪",
        "bld_banner":       "BUILDER'S CHALLENGE",
        "bld_target":       "🎯 Target Pattern",
        "bld_your":         "🏗️ Your Canvas",
        "bld_blocks":       "Blocks: {}",
        "bld_reset":        "🔄 Reset",
        "bld_check":        "✅ Check My Build!",
        "bld_perfect":      "🏆 Perfect build! +{} XP",
        "bld_close":        "Close! {}% match",
        "bld_try":          "Keep building! {}% match",
        "emo_banner":       "EMOTION EXPLORER",
        "emo_scenario":     "💭 Scenario",
        "emo_q":            "❓ What emotion is this person feeling?",
        "emo_correct":      "✅ Correct! +20 XP",
        "emo_wrong":        "❌ It was: {}",
        "emo_win_msg":      "Great empathy! 💛",
        "emo_lose_msg":     "Keep learning! 🌱",
        "tri_banner":       "BRAIN TRIVIA",
        "tri_question":     "Q{} of {} — {} left",
        "tri_correct":      "✅ Correct! {}",
        "tri_wrong":        "❌ Answer: {}",
        "tri_timeout":      "⏰ Time's up!",
        "tri_result":       "You got {}/{} correct! 🧠",
        "tri_genius":       "Genius-level! 🏆",
        "tri_great":        "Great effort! 💪",
        "tri_keep":         "Keep learning! 🌱",
        "prog_banner":      "YOUR PROGRESS",
        "prog_subtitle":    "Track your skills across all games!",
        "prog_level":       "Level",
        "prog_total_xp":    "Total XP",
        "prog_badges":      "Badges",
        "prog_total_games": "Total Games",
        "prog_xp_label":    lambda lv: f"⚡ Level {lv} → Level {lv+1}",
        "prog_per_game":    "  📊 Per-Game Stats",
        "prog_all_badges":  "  🎖 All Badges",
        "prog_no_badge":    "🎯 Complete games to earn your first badge!",
        "prog_attempts":    "Attempts",
        "prog_best":        "Best",
        "prog_last":        "Last",
        "prog_wins":        "Wins",
        "back_dash":        "🏠 Back to Dashboard",
        "btn_dashboard":    "🏠 Dashboard",
        "res_win":          "AMAZING! 🏆",
        "res_lose":         "GOOD TRY! 💪",
        "res_xp":           lambda s: f"⚡ +{s} XP EARNED",
        "btn_next":         "▶  Next Game",
        "btn_dash_popup":   "🏠  Dashboard",
        "emo_phase1_label": "Phase 1: Identify the Feeling",
        "emo_phase2_label": "Phase 2: Choose the Best Response",
        "emo_insight":      "💡 Empathy Insight",
        "emo_phase2_btn":   "➡️  Now: What's the best response?",
        "bld_goal":         "🎯 Goal",
        "bld_progress":     "📊 Progress",
        "bld_cells":        "{} / {} cells",
        "game_labels": {
            "detective": ("🔍", "Digital Detective",    "🔍 Digital Detective"),
            "story":     ("📖", "Story Recall",          "📖 Story Recall"),
            "builder":   ("🏗️", "Builder's Challenge",  "🏗️ Builder's Challenge"),
            "emotion":   ("💛", "Emotion Explorer",      "💛 Emotion Explorer"),
            "trivia":    ("🧠", "Brain Trivia",           "🧠 Brain Trivia"),
        },
    },

    "hi": {
        "app_title":        "स्किलक्वेस्ट",
        "navigate":         "नेविगेट",
        "nav_dashboard":    "डैशबोर्ड",
        "nav_detective":    "जासूस",
        "nav_story":        "कहानी",
        "nav_builder":      "बिल्डर",
        "nav_emotions":     "भावनाएं",
        "nav_trivia":       "ट्रिविया",
        "nav_progress":     "प्रगति",
        "lang_btn":         "🇬🇧 English",
        "topbar":           lambda lv, xp, b: f"⚡ स्तर {lv}   🏆 {xp} XP   🎖 {b} बैज",
        "splash_tagline":   "सीखो  •  खेलो  •  बढ़ो  •  चमको ✨",
        "splash_play":      "  🚀  चलो खेलें!  ",
        "splash_sub":       "उम्र 10–14  •  5 खेल  •  XP और बैज जीतो!",
        "splash_games":     [("🔍","जासूस"),("📖","कहानी"),("🏗️","बिल्डर"),("💛","भावनाएं"),("🧠","ट्रिविया")],
        "dash_welcome":     "🚀  नमस्ते, एक्सप्लोरर!",
        "dash_subtitle":    "दिमाग को तराशो  •  भविष्य बनाओ  •  सफलता पाओ ✨",
        "dash_total_xp":    "कुल XP",
        "dash_stats_head":  "  📊  आपके आँकड़े",
        "dash_adventure":   "  🎯  अपना खेल चुनो",
        "dash_badges_head": "  🎖  आपके बैज",
        "dash_no_badge":    "🎯  बैज पाने के लिए खेल पूरा करो!",
        "stat_level":       "स्तर",
        "stat_xp":          "कुल XP",
        "stat_badges":      "बैज",
        "stat_games":       "खेल",
        "card_best":        "सर्वश्रेष्ठ",
        "card_wins":        "जीत",
        "card_plays":       "खेले",
        "btn_play":         "▶  खेलो",
        "tag_detective":    "सुराग खोजो और रहस्य सुलझाओ!",
        "tag_story":        "पढ़ो, याद करो और जवाब दो!",
        "tag_builder":      "पैटर्न से मिलाओ — ब्लॉक-दर-ब्लॉक!",
        "tag_emotion":      "भावनाएं पहचानो और सहानुभूति बढ़ाओ!",
        "tag_trivia":       "8 समयबद्ध प्रश्न — तथ्य और विज्ञान!",
        "title_detective":  "डिजिटल जासूस",
        "title_story":      "कहानी याद",
        "title_builder":    "बिल्डर चुनौती",
        "title_emotion":    "भावना एक्सप्लोरर",
        "title_trivia":     "ब्रेन ट्रिविया",
        "det_banner":       "डिजिटल जासूस",
        "det_case_brief":   "📋 केस विवरण",
        "det_time":         "⏱️ समय",
        "det_clues_found":  "🔦 मिले सुराग",
        "det_reveal_tip":   "💡 आरोप लगाने से\nपहले सब सुराग खोलो!",
        "det_clue_locked":  "  🔒  सुराग #{} — जांच के लिए क्लिक करें!",
        "det_evidence":     "🔦 सबूत बोर्ड — हर सुराग जांचने के लिए क्लिक करें!",
        "det_suspects":     "🕵️ संदिग्ध — किसने किया?",
        "det_accuse":       "⚖️ आरोप",
        "det_clue_toast":   "🔦 सुराग #{} मिला! +10 XP",
        "det_win_msg":      "आपने केस सुलझा लिया! 🕵️",
        "det_lose_msg":     "गलत! असली दोषी {} था!",
        "sto_banner":       "कहानी याद",
        "sto_read_tip":     "📖 इस कहानी को ध्यान से पढ़ो — फिर याददाश्त से जवाब दो!",
        "sto_start_btn":    "✅  पढ़ लिया! प्रश्न शुरू करें →",
        "sto_question":     "प्रश्न {} / {}",
        "sto_correct":      "✅ सही! +20 XP",
        "sto_wrong":        "❌ सही जवाब था: {}",
        "sto_win_msg":      "शानदार याददाश्त! 📖",
        "sto_lose_msg":     "अभ्यास जारी रखो! 💪",
        "bld_banner":       "बिल्डर चुनौती",
        "bld_target":       "🎯 लक्ष्य पैटर्न",
        "bld_your":         "🏗️ आपका कैनवास",
        "bld_blocks":       "ब्लॉक: {}",
        "bld_reset":        "🔄 रीसेट",
        "bld_check":        "✅ मेरा निर्माण जांचें!",
        "bld_perfect":      "🏆 परफेक्ट! +{} XP",
        "bld_close":        "लगभग! {}% मेल",
        "bld_try":          "बनाते रहो! {}% मेल",
        "emo_banner":       "भावना एक्सप्लोरर",
        "emo_scenario":     "💭 परिदृश्य",
        "emo_q":            "❓ यह व्यक्ति क्या महसूस कर रहा है?",
        "emo_correct":      "✅ सही! +20 XP",
        "emo_wrong":        "❌ सही था: {}",
        "emo_win_msg":      "शानदार सहानुभूति! 💛",
        "emo_lose_msg":     "सीखते रहो! 🌱",
        "tri_banner":       "ब्रेन ट्रिविया",
        "tri_question":     "प्र{} / {} — {} बचे",
        "tri_correct":      "✅ सही! {}",
        "tri_wrong":        "❌ जवाब: {}",
        "tri_timeout":      "⏰ समय खत्म!",
        "tri_result":       "आपने {}/{} सही किए! 🧠",
        "tri_genius":       "प्रतिभाशाली! 🏆",
        "tri_great":        "शानदार प्रयास! 💪",
        "tri_keep":         "सीखते रहो! 🌱",
        "prog_banner":      "आपकी प्रगति",
        "prog_subtitle":    "सभी खेलों में अपने कौशल को ट्रैक करो!",
        "prog_level":       "स्तर",
        "prog_total_xp":    "कुल XP",
        "prog_badges":      "बैज",
        "prog_total_games": "कुल खेल",
        "prog_xp_label":    lambda lv: f"⚡ स्तर {lv} → स्तर {lv+1}",
        "prog_per_game":    "  📊 प्रति खेल आँकड़े",
        "prog_all_badges":  "  🎖 सभी बैज",
        "prog_no_badge":    "🎯 बैज पाने के लिए खेल पूरा करो!",
        "prog_attempts":    "प्रयास",
        "prog_best":        "सर्वश्रेष्ठ",
        "prog_last":        "अंतिम",
        "prog_wins":        "जीत",
        "back_dash":        "🏠 डैशबोर्ड पर वापस",
        "btn_dashboard":    "🏠 डैशबोर्ड",
        "res_win":          "शाबाश! 🏆",
        "res_lose":         "अच्छा प्रयास! 💪",
        "res_xp":           lambda s: f"⚡ +{s} XP मिले",
        "btn_next":         "▶  अगला खेल",
        "btn_dash_popup":   "🏠  डैशबोर्ड",
        "emo_phase1_label": "चरण 1: भावना पहचानो",
        "emo_phase2_label": "चरण 2: सबसे अच्छा जवाब चुनो",
        "emo_insight":      "💡 सहानुभूति का ज्ञान",
        "emo_phase2_btn":   "➡️  अब: सबसे अच्छा जवाब क्या है?",
        "bld_goal":         "🎯 लक्ष्य",
        "bld_progress":     "📊 प्रगति",
        "bld_cells":        "{} / {} ब्लॉक",
        "game_labels": {
            "detective": ("🔍", "डिजिटल जासूस",    "🔍 डिजिटल जासूस"),
            "story":     ("📖", "कहानी याद",         "📖 कहानी याद"),
            "builder":   ("🏗️", "बिल्डर चुनौती",   "🏗️ बिल्डर चुनौती"),
            "emotion":   ("💛", "भावना एक्सप्लोरर", "💛 भावना एक्सप्लोरर"),
            "trivia":    ("🧠", "ब्रेन ट्रिविया",    "🧠 ब्रेन ट्रिविया"),
        },
    },
}

# ═══════════════════════════════════════════════════════════════════════════
#  GAME CONTENT — ENGLISH
# ═══════════════════════════════════════════════════════════════════════════

MYSTERIES_EN = [
    {
        "title": "🏆 The Missing Trophy",
        "story": "The school's golden trophy vanished overnight! Three students were seen near the case. Study every clue carefully before making your accusation — a false accusation hurts an innocent person!",
        "clues": [
            "🔦 Muddy footprint on the floor — distinctive star-pattern sole.",
            "📝 A note found inside: 'I'll return it after the tournament.'",
            "👟 Only one student owns star-pattern boots: Alex.",
            "📅 Trophy disappeared on a rainy Tuesday night.",
            "🎒 A wet umbrella was found in Locker #7 — assigned to Alex.",
        ],
        "suspects": [
            {"name": "Alex",  "desc": "Soccer player, owns star-pattern boots", "emoji": "⚽"},
            {"name": "Jamie", "desc": "Chess club member, always wears sneakers", "emoji": "♟️"},
            {"name": "Casey", "desc": "Science fair winner, wears sandals", "emoji": "🔬"},
        ],
        "answer": 0,
        "explanation": "Alex wears the exact star-pattern boots matching the muddy print, Locker #7 is his, and the note hints at tournament motivation.",
    },
    {
        "title": "🎨 The Phantom Painter",
        "story": "A stunning mural appeared on the school wall over the weekend. The principal has three suspects with weekend access. Examine all evidence before pointing fingers!",
        "clues": [
            "🎨 Rare ultramarine blue paint — sold at only one local art store.",
            "🖌️ Brush strokes indicate a left-handed painter throughout.",
            "📷 Security camera caught someone in a phoenix-logo hoodie.",
            "🧤 Blue-stained left-handed glove found in the art supply closet.",
            "📋 Store records: only Rowan bought supplies at that art store.",
        ],
        "suspects": [
            {"name": "Rowan",  "desc": "Left-handed, wears phoenix hoodie, art store receipt", "emoji": "🎭"},
            {"name": "Morgan", "desc": "Right-handed, plain jacket, no art store visit", "emoji": "🧥"},
            {"name": "Taylor", "desc": "Left-handed, tiger hoodie, no art store receipt", "emoji": "🐯"},
        ],
        "answer": 0,
        "explanation": "Rowan is left-handed, wears the phoenix hoodie, and has the art store receipt. All three clues point exclusively to Rowan.",
    },
    {
        "title": "🍕 The Stolen Recipe",
        "story": "The prize-winning pizza recipe vanished from the kitchen safe. The restaurant owner suspects an inside job. Gather all clues before accusing anyone!",
        "clues": [
            "🍕 Tomato sauce smudges on the safe handle — fresh.",
            "👨‍🍳 Recipe was last confirmed present at Tuesday's lunch shift.",
            "📱 A cloud-backup photo of the recipe was traced to an account.",
            "🔑 Only Chef Marco and Sam have keys to the safe.",
            "💼 Sam left work Tuesday evening with an unusually bulging bag.",
        ],
        "suspects": [
            {"name": "Chef Marco", "desc": "Senior cook, has key, was off on Tuesday", "emoji": "👨‍🍳"},
            {"name": "Sam",        "desc": "Assistant, has key, left with suspicious bag", "emoji": "🎒"},
            {"name": "Lee",        "desc": "Dishwasher — has no key access at all", "emoji": "🍽️"},
        ],
        "answer": 1,
        "explanation": "Sam had a safe key, was present on Tuesday, left with a suspicious bag, and the cloud photo traced to his device. Marco was off that day. Lee had no key.",
    },
    {
        "title": "💻 The Hacked Scoreboard",
        "story": "Someone changed all scores on the school gaming leaderboard overnight. The IT teacher needs your help to identify the hacker from three suspects.",
        "clues": [
            "💻 Hack occurred at 11:47 PM via the school WiFi network.",
            "🔍 Login logs clearly show username 'Pixel_Pro99' was used.",
            "📡 School WiFi signal only reaches within a two-block radius.",
            "🏠 Only Zara lives within two blocks of school and uses 'Pixel_Pro99'.",
            "📱 A screenshot taken before the hack was found on Zara's phone.",
        ],
        "suspects": [
            {"name": "Zara",  "desc": "Gamer, lives near school, username 'Pixel_Pro99'", "emoji": "🎮"},
            {"name": "Bruno", "desc": "Top scorer who was demoted, lives far away", "emoji": "😤"},
            {"name": "Nina",  "desc": "Coding student, outside WiFi range at night", "emoji": "💻"},
        ],
        "answer": 0,
        "explanation": "Zara used 'Pixel_Pro99', lives within WiFi range, and had pre-hack screenshots on her phone. Bruno and Nina had no WiFi access from their homes.",
    },
    {
        "title": "📚 The Library Book Mystery",
        "story": "A rare first edition book disappeared from the locked library archive. Only three people had access keys that week.",
        "clues": [
            "📖 Book was last seen on Wednesday afternoon during inventory.",
            "🔑 Access logs show three key uses: Maya (Wed 2pm), Ethan (Thu 9am), Sophia (Fri 3pm).",
            "📦 Security noticed Sophia carrying a large backpack on Friday evening.",
            "💰 The book appeared for sale online Saturday using Sophia's email.",
            "🎒 Sophia's backpack was unusually heavy according to multiple witnesses.",
        ],
        "suspects": [
            {"name": "Maya",   "desc": "Senior librarian, accessed Wed afternoon only", "emoji": "👩‍🏫"},
            {"name": "Ethan",  "desc": "Student volunteer, accessed Thursday morning", "emoji": "👨‍🎓"},
            {"name": "Sophia", "desc": "Research assistant, heavy backpack Friday", "emoji": "🎒"},
        ],
        "answer": 2,
        "explanation": "Sophia had access on Friday, carried a suspiciously heavy backpack, and the book appeared online using her email. All evidence points to Sophia.",
    },
]

STORIES_EN = [
    {
        "title": "🌊 The Ocean Rescue",
        "text": (
            "Maya was swimming near the coral reef when she spotted a small dolphin tangled in a fishing net. "
            "She dove down, heart pounding, and carefully began cutting the ropes with her diving knife. "
            "The dolphin thrashed wildly but Maya held on, working with steady hands. "
            "After three long minutes, the last rope snapped free. The dolphin circled her twice, "
            "then leapt high into the golden afternoon air. Maya surfaced, tears and seawater mixing on her face. "
            "A crowd on the beach erupted in cheers. Maya had learned that courage is acting despite your fear."
        ),
        "questions": [
            ("What was tangled in the fishing net?",
             ["A sea turtle", "A dolphin", "A small shark", "A large fish"], 1),
            ("What tool did Maya use to free it?",
             ["Her bare hands", "Scissors", "A diving knife", "A boat hook"], 2),
            ("How long did the rescue take?",
             ["One minute", "Two minutes", "Three minutes", "Five minutes"], 2),
            ("What did the dolphin do after being freed?",
             ["Swam away instantly", "Attacked Maya", "Circled twice then leapt", "Stayed still"], 2),
            ("What lesson does the story teach?",
             ["Swimming is dangerous", "Always carry a knife", "Courage means acting despite fear", "Dolphins are friendly"], 2),
        ],
    },
    {
        "title": "🌋 The Volcano Village",
        "text": (
            "When Mount Karela began to rumble, twelve-year-old Theo ran to warn his village. "
            "His grandfather had taught him the old warning signs — the rotten-egg smell of sulfur, "
            "the absence of birdsong, the cracking earth beneath his feet. "
            "Theo banged on every door, leading sixty villagers up the mountain path to safety. "
            "Behind them, lava swallowed the valley in a slow, silent orange tide. "
            "Theo didn't look back. He counted every single person instead. All sixty. All safe. "
            "His grandfather had said: 'Knowledge is only powerful when you share it.'"
        ),
        "questions": [
            ("Who taught Theo the warning signs?",
             ["His teacher", "A scientist", "His grandfather", "His mother"], 2),
            ("How many villagers did Theo lead to safety?",
             ["Twenty", "Forty", "Sixty", "One hundred"], 2),
            ("Which of these was NOT mentioned as a warning sign?",
             ["Rotten-egg smell", "No birdsong", "Cracking earth", "Heavy rainfall"], 3),
            ("What did Theo do instead of watching the lava?",
             ["He ran faster", "He took photos", "He counted every person", "He cried"], 2),
            ("What was his grandfather's lesson?",
             ["Run from danger", "Knowledge is only powerful when shared", "Trust no one", "Save yourself first"], 1),
        ],
    },
    {
        "title": "🤖 Robot in the Library",
        "text": (
            "ARIA-7 was a library robot who had read every book — except one. "
            "Locked in the basement was a handwritten journal belonging to the library's founder, Dr. Chen. "
            "When a flood threatened the basement, ARIA-7 waterproofed herself using plastic sheeting "
            "and descended through knee-deep water. She retrieved the fragile journal, "
            "then dried each page carefully with her internal heat coils over four hours. "
            "She shelved it under a new section she created: 'Irreplaceable Treasures.' "
            "She left a sticky note: 'Knowledge is worth getting wet for. — ARIA-7.'"
        ),
        "questions": [
            ("What one book had ARIA-7 NOT read?",
             ["A science textbook", "A comic collection", "Dr. Chen's journal", "A dictionary"], 2),
            ("How did ARIA-7 protect herself from the flood?",
             ["She called for help", "She used plastic sheeting", "She wore a diving suit", "She didn't enter"], 1),
            ("How did ARIA-7 dry the journal's pages?",
             ["A hairdryer", "Paper towels", "Left in the sun", "Her internal heat coils"], 3),
            ("What new section did ARIA-7 create?",
             ["Rare Books", "Basement Archives", "Irreplaceable Treasures", "Dr. Chen Collection"], 2),
            ("Where was ARIA-7 found the next morning?",
             ["In the basement", "At the entrance", "Recharging quietly", "She had left the library"], 2),
        ],
    },
    {
        "title": "💪 The Courage Test",
        "text": (
            "Priya had always been terrified of public speaking — her voice shook, her hands trembled, "
            "her mind went blank. When her class had to present science projects, she almost pretended to be sick. "
            "But her lab partner Dion had broken his arm the day before and couldn't present. "
            "Priya knew she had to do it alone. Standing at the podium, her voice shook for the first ten seconds. "
            "Then she spotted Dion's encouraging smile from the front row. She remembered: the research was brilliant. "
            "The ideas were hers. She spoke clearly for eight full minutes. "
            "The class gave her a standing ovation. She never feared the stage again."
        ),
        "questions": [
            ("What was Priya afraid of?",
             ["Spiders", "Science class", "Public speaking", "Her teacher"], 2),
            ("Why couldn't Dion present?",
             ["He was sick", "He forgot the project", "He was on holiday", "He broke his arm"], 3),
            ("How long did Priya's voice shake?",
             ["The whole time", "One minute", "Ten seconds", "Never shook"], 2),
            ("What helped Priya calm down?",
             ["Taking deep breaths", "Seeing Dion's encouraging smile", "Looking at the ceiling", "Closing her eyes"], 1),
            ("How long did Priya's presentation last?",
             ["Two minutes", "Five minutes", "Eight minutes", "Twelve minutes"], 2),
        ],
    },
    {
        "title": "🚀 The Mars Mission",
        "text": (
            "Commander Wei had spent seven months traveling to Mars when disaster struck. "
            "A micrometeorite punctured the ship's water recycling system, and they were losing precious water fast. "
            "With only three days to reach Mars, Wei had to make a choice: use the emergency water for drinking, "
            "or use it to cool the overheating navigation computer. Without the computer, they'd miss Mars entirely. "
            "Wei chose the computer, then rationed the remaining water to one sip per day for the crew. "
            "They landed on Mars with twelve hours of oxygen to spare, parched but alive. "
            "Wei learned that sometimes the hardest decisions save the most lives."
        ),
        "questions": [
            ("How long had the journey to Mars taken so far?",
             ["Three months", "Five months", "Seven months", "Nine months"], 2),
            ("What damaged the water system?",
             ["An asteroid", "A micrometeorite", "A solar flare", "Equipment failure"], 1),
            ("What did Commander Wei use the emergency water for?",
             ["Drinking only", "Cooking food", "Cooling the navigation computer", "Growing plants"], 2),
            ("How much oxygen did they have left when landing?",
             ["Twelve hours", "Twenty-four hours", "Two days", "No information given"], 0),
            ("What lesson does the story teach?",
             ["Space travel is dangerous", "Always bring extra water", "Hard decisions can save lives", "Computers are more important"], 2),
        ],
    },
]

EMOTION_SCENARIOS_EN = [
    {
        "situation": "🏫 Your best friend didn't invite you to their birthday party. You found out from another classmate.",
        "question": "What emotion would you MOST likely feel?",
        "options": ["😄 Pure excitement for them", "😢 Hurt and left out", "😴 Completely unbothered", "😤 Extremely furious"],
        "answer": 1,
        "empathy": "Feeling hurt and left out is completely natural and valid. It shows you care about the friendship. Remember — there may be reasons you don't know yet!",
        "follow_up": "What is the BEST way to handle this situation?",
        "fu_options": ["Ignore your friend forever", "Tell everyone your friend is a bad person", "Calmly talk to your friend about how you feel", "Cry alone and say nothing forever"],
        "fu_answer": 2,
        "fu_lesson": "Communicating calmly and honestly is almost always the best solution. It shows emotional maturity and often resolves misunderstandings quickly.",
    },
    {
        "situation": "🎓 You studied very hard for a test but scored lower than someone who barely studied.",
        "question": "Which COMBINATION of emotions might you feel?",
        "options": ["😊 Purely happy and proud", "😟 Disappointed and confused", "😂 Amused — it's funny", "😴 Totally indifferent"],
        "answer": 1,
        "empathy": "Feeling disappointed after hard work that didn't pay off is completely understandable. But remember — effort builds real, lasting skills. One score does not define your potential!",
        "follow_up": "What is the BEST mindset to adopt?",
        "fu_options": ["Give up — studying is pointless", "Reflect on how to improve your study method", "Feel secretly angry at the other student", "Decide to copy next time"],
        "fu_answer": 1,
        "fu_lesson": "A growth mindset — reflecting and adapting your approach — is the most powerful learning tool you can develop.",
    },
    {
        "situation": "⚽ Your team loses an important match because of a mistake YOU made in the final minute.",
        "question": "What emotion would you most likely feel FIRST?",
        "options": ["😎 Completely cool and unbothered", "😔 Guilt and embarrassment", "😄 Joyful and carefree", "😤 Angry at your teammates"],
        "answer": 1,
        "empathy": "Feeling guilty after a mistake shows that you care — that is actually a strength! The key is to channel it productively rather than letting it become shame.",
        "follow_up": "What should you say to your teammates?",
        "fu_options": ["'It's the coach's fault, not mine.'", "'I'm sorry — I'll train harder for next time.'", "Say nothing and avoid everyone", "'They should have passed to me more.'"],
        "fu_answer": 1,
        "fu_lesson": "A genuine apology and a commitment to improve builds trust. Owning your mistakes is a sign of emotional maturity and true leadership.",
    },
    {
        "situation": "🎨 You spent three hours on a drawing, but some classmates laughed at it when you shared it.",
        "question": "Which emotion is MOST valid to feel here?",
        "options": ["😄 Delighted by their reaction", "😢 Embarrassed and hurt", "😴 Completely unbothered", "😤 Angry only at the teacher"],
        "answer": 1,
        "empathy": "Having your honest effort mocked hurts deeply. But sharing what you made took real courage — that bravery is worth more than their opinion.",
        "follow_up": "What is the HEALTHIEST next step?",
        "fu_options": ["Never create anything and share again", "Keep creating and find supportive people", "Make something terrible as revenge", "Laugh along even when it hurts inside"],
        "fu_answer": 1,
        "fu_lesson": "Keep creating. Find your people — those who encourage your unique voice. Every great artist faced mockery at some point.",
    },
    {
        "situation": "🤝 A new student joins your class and sits alone at lunch every day for a whole week.",
        "question": "What emotion is the new student most likely experiencing?",
        "options": ["😄 Excitement about independence", "😔 Loneliness and anxiety", "😤 Annoyance at everyone", "😴 Total relaxation and peace"],
        "answer": 1,
        "empathy": "Loneliness in a new environment is incredibly common and can feel overwhelming. Being the one person who reaches out can genuinely change someone's entire experience at school.",
        "follow_up": "What would be the MOST empathetic thing you could do?",
        "fu_options": ["Wait for them to approach you first", "Ask a teacher to force them into a group", "Go sit with them and introduce yourself", "Assume they clearly prefer being alone"],
        "fu_answer": 2,
        "fu_lesson": "Proactive empathy — reaching out without being asked — is one of the most powerful social skills you can develop.",
    },
]

TRIVIA_QUESTIONS_EN = [
    {"q": "🌍 What is the largest ocean on Earth?",             "opts": ["Atlantic", "Indian", "Pacific", "Arctic"],           "ans": 2, "fact": "The Pacific covers more than 30% of Earth's entire surface!"},
    {"q": "🔢 What is 15 × 15?",                               "opts": ["200", "225", "215", "235"],                          "ans": 1, "fact": "15² = 225. Any number ending in 5 squared always ends in 25!"},
    {"q": "🧬 What gas do plants absorb during photosynthesis?","opts": ["Oxygen", "Nitrogen", "Carbon Dioxide", "Hydrogen"],  "ans": 2, "fact": "Plants absorb CO₂ and release oxygen — the reverse of what we do!"},
    {"q": "🏛️ Where are the Great Pyramids of Giza located?",   "opts": ["Morocco", "Egypt", "Sudan", "Libya"],                "ans": 1, "fact": "The Great Pyramid was the world's tallest structure for 3,800 years!"},
    {"q": "🎵 How many keys does a standard piano have?",       "opts": ["72", "76", "88", "96"],                              "ans": 2, "fact": "A standard piano has 88 keys: 52 white and 36 black!"},
    {"q": "⚡ Who is credited with inventing the telephone?",   "opts": ["Thomas Edison", "Nikola Tesla", "A.G. Bell", "Marconi"], "ans": 2, "fact": "Bell made the first successful telephone call on March 10, 1876!"},
    {"q": "🌙 How long does the Moon take to orbit Earth?",     "opts": ["7 days", "14 days", "27 days", "365 days"],          "ans": 2, "fact": "The Moon takes 27.3 days to orbit Earth — called a sidereal month!"},
    {"q": "🦈 What is the fastest fish in the ocean?",         "opts": ["Great White Shark", "Bluefin Tuna", "Sailfish", "Mahi-Mahi"], "ans": 2, "fact": "The sailfish can reach speeds of up to 110 km/h — incredible!"},
    {"q": "📚 Who wrote the Harry Potter series?",             "opts": ["Roald Dahl", "J.K. Rowling", "C.S. Lewis", "Philip Pullman"], "ans": 1, "fact": "Rowling wrote early Harry Potter drafts in Edinburgh cafes!"},
    {"q": "🧮 What is pi to 2 decimal places?",                "opts": ["3.12", "3.41", "3.14", "3.16"],                      "ans": 2, "fact": "Pi (3.14159…) is irrational — its digits never repeat or end!"},
    {"q": "🦋 How many stages are in a butterfly's life cycle?","opts": ["Two", "Three", "Four", "Five"],                     "ans": 2, "fact": "Egg → Caterpillar → Chrysalis → Butterfly — four amazing stages!"},
    {"q": "🏔️ What is the world's highest mountain?",          "opts": ["K2", "Kangchenjunga", "Mount Everest", "Lhotse"],    "ans": 2, "fact": "Everest stands at 8,848.86 metres above sea level!"},
    {"q": "🩸 What organ pumps blood around your body?",        "opts": ["Liver", "Lungs", "Heart", "Kidney"],                 "ans": 2, "fact": "Your heart beats about 100,000 times every single day!"},
    {"q": "🌡️ At what temperature (°C) does water boil at sea level?", "opts": ["90°C", "95°C", "100°C", "105°C"],            "ans": 2, "fact": "Water boils at exactly 100°C at sea level — lower at altitude!"},
    {"q": "🔭 What is the closest star to Earth (excluding the Sun)?", "opts": ["Sirius", "Betelgeuse", "Proxima Centauri", "Vega"], "ans": 2, "fact": "Proxima Centauri is 4.24 light-years away — still impossibly far!"},
    {"q": "🌎 What is the capital of Australia?",              "opts": ["Sydney", "Melbourne", "Canberra", "Brisbane"],       "ans": 2, "fact": "Canberra was chosen as a compromise between Sydney and Melbourne!"},
    {"q": "🦴 How many bones does an adult human have?",        "opts": ["186", "206", "246", "306"],                         "ans": 1, "fact": "Babies are born with 270 bones, but many fuse together as we grow!"},
    {"q": "⚛️ What is the chemical symbol for gold?",          "opts": ["Go", "Gd", "Au", "Ag"],                             "ans": 2, "fact": "Au comes from the Latin word 'aurum' meaning 'shining dawn'!"},
    {"q": "🌋 What is molten rock called when it's underground?","opts": ["Lava", "Magma", "Igneous", "Basalt"],             "ans": 1, "fact": "It's magma underground, but becomes lava once it erupts!"},
    {"q": "🎨 What are the three primary colors?",              "opts": ["Red, Blue, Yellow", "Red, Green, Blue", "Orange, Purple, Green", "Black, White, Gray"], "ans": 0, "fact": "Primary colors can't be made by mixing other colors!"},
]

# ═══════════════════════════════════════════════════════════════════════════
#  GAME CONTENT — HINDI
# ═══════════════════════════════════════════════════════════════════════════

MYSTERIES_HI = [
    {
        "title": "🏆 गायब हुई ट्रॉफी",
        "story": "स्कूल की सुनहरी ट्रॉफी रात भर में गायब हो गई! तीन छात्र केस के पास देखे गए। आरोप लगाने से पहले हर सुराग ध्यान से पढ़ो — गलत आरोप एक निर्दोष इंसान को चोट पहुंचाता है!",
        "clues": [
            "🔦 फर्श पर कीचड़ भरा पैरों का निशान — खास स्टार-पैटर्न का तलवा।",
            "📝 अंदर मिली एक पर्ची: 'टूर्नामेंट के बाद वापस कर दूंगा।'",
            "👟 सिर्फ एक छात्र के पास स्टार-पैटर्न वाले जूते हैं: अर्जुन।",
            "📅 ट्रॉफी मंगलवार की बारिश वाली रात गायब हुई।",
            "🎒 लॉकर #7 में भीगी छतरी मिली — वह लॉकर अर्जुन का है।",
        ],
        "suspects": [
            {"name": "अर्जुन", "desc": "फुटबॉल खिलाड़ी, स्टार-पैटर्न बूट पहनता है", "emoji": "⚽"},
            {"name": "रोहन",  "desc": "शतरंज क्लब का सदस्य, हमेशा स्नीकर पहनता है", "emoji": "♟️"},
            {"name": "सोनिया","desc": "विज्ञान मेले की विजेता, सैंडल पहनती है", "emoji": "🔬"},
        ],
        "answer": 0,
        "explanation": "अर्जुन के जूते कीचड़ के निशान से बिल्कुल मेल खाते हैं, लॉकर #7 उसका है, और पर्ची टूर्नामेंट की प्रेरणा की ओर इशारा करती है। तीनों सुराग अर्जुन की ओर इशारा करते हैं।",
    },
    {
        "title": "🎨 रहस्यमय चित्रकार",
        "story": "सप्ताहांत में स्कूल की दीवार पर एक शानदार भित्तिचित्र दिख गया। प्रिंसिपल के पास तीन संदिग्ध हैं जिनके पास सप्ताहांत में प्रवेश था। आरोप लगाने से पहले सभी सबूत जांचो!",
        "clues": [
            "🎨 दुर्लभ गहरा नीला रंग — केवल एक स्थानीय आर्ट शॉप में मिलता है।",
            "🖌️ ब्रश के निशान दिखाते हैं कि चित्रकार बाएं हाथ से काम करता था।",
            "📷 सुरक्षा कैमरे में फीनिक्स लोगो वाली हूडी पहने कोई दिखा।",
            "🧤 आर्ट सप्लाई की अलमारी में नीले रंग से सना बाएं हाथ का दस्ताना मिला।",
            "📋 दुकान के रिकॉर्ड: केवल रवि ने उस आर्ट स्टोर से सामान खरीदा।",
        ],
        "suspects": [
            {"name": "रवि",   "desc": "बाएं हाथ से काम करता है, फीनिक्स हूडी, दुकान की रसीद", "emoji": "🎭"},
            {"name": "मोहन",  "desc": "दाएं हाथ से काम करता है, सादी जैकेट, आर्ट स्टोर नहीं गया", "emoji": "🧥"},
            {"name": "तारा",  "desc": "बाएं हाथ से काम करती है, बाघ हूडी, दुकान की रसीद नहीं", "emoji": "🐯"},
        ],
        "answer": 0,
        "explanation": "रवि बाएं हाथ से काम करता है, फीनिक्स हूडी पहनता है, और उसके पास आर्ट स्टोर की रसीद है। तीनों स्वतंत्र सुराग केवल रवि की ओर इशारा करते हैं।",
    },
    {
        "title": "🍕 चोरी हुई रेसिपी",
        "story": "पुरस्कार विजेता पिज्जा रेसिपी रसोई की तिजोरी से गायब हो गई। रेस्तरां का मालिक अंदरूनी चोरी का शक करता है। आरोप लगाने से पहले सभी सुराग इकट्ठा करो!",
        "clues": [
            "🍕 तिजोरी के हैंडल पर ताज़ा टमाटर सॉस के धब्बे।",
            "👨‍🍳 रेसिपी मंगलवार की दोपहर की शिफ्ट में आखिरी बार देखी गई थी।",
            "📱 रेसिपी की क्लाउड-बैकअप फोटो एक अकाउंट से ट्रेस हुई।",
            "🔑 केवल शेफ राज और सैम के पास तिजोरी की चाबी है।",
            "💼 सैम मंगलवार शाम को असामान्य रूप से भारे बैग के साथ गया।",
        ],
        "suspects": [
            {"name": "शेफ राज", "desc": "वरिष्ठ रसोइया, चाबी है, मंगलवार को छुट्टी पर था", "emoji": "👨‍🍳"},
            {"name": "सैम",     "desc": "सहायक, चाबी है, संदिग्ध बैग के साथ गया", "emoji": "🎒"},
            {"name": "लव",      "desc": "बर्तन धोने वाला — तिजोरी की कोई चाबी नहीं", "emoji": "🍽️"},
        ],
        "answer": 1,
        "explanation": "सैम के पास तिजोरी की चाबी थी, वह मंगलवार को मौजूद था, भारे बैग के साथ गया, और क्लाउड फोटो उसके डिवाइस से ट्रेस हुई। राज छुट्टी पर था। लव के पास कोई चाबी नहीं थी।",
    },
    {
        "title": "💻 हैक हुआ स्कोरबोर्ड",
        "story": "किसी ने रात भर में स्कूल के गेमिंग लीडरबोर्ड के सभी स्कोर बदल दिए। IT शिक्षक को तीन संदिग्धों में से हैकर खोजने में मदद चाहिए।",
        "clues": [
            "💻 हैक रात 11:47 बजे स्कूल के WiFi नेटवर्क से हुई।",
            "🔍 लॉगिन लॉग में साफ़ दिखता है कि 'Pixel_Pro99' यूज़रनेम इस्तेमाल हुआ।",
            "📡 स्कूल का WiFi सिग्नल केवल दो ब्लॉक की दूरी तक पहुंचता है।",
            "🏠 केवल ज़ारा स्कूल से दो ब्लॉक के अंदर रहती है और 'Pixel_Pro99' यूज़रनेम रखती है।",
            "📱 हैक से पहले का स्क्रीनशॉट ज़ारा के फोन में मिला।",
        ],
        "suspects": [
            {"name": "ज़ारा",  "desc": "गेमर, स्कूल के पास रहती है, यूज़रनेम 'Pixel_Pro99'", "emoji": "🎮"},
            {"name": "ब्रूनो", "desc": "टॉप स्कोरर जिसे डिमोट किया गया, दूर रहता है", "emoji": "😤"},
            {"name": "नीना",  "desc": "कोडिंग छात्रा, रात को WiFi रेंज से बाहर", "emoji": "💻"},
        ],
        "answer": 0,
        "explanation": "ज़ारा ने 'Pixel_Pro99' इस्तेमाल किया, WiFi रेंज में रहती है, और उसके फोन में हैक से पहले का स्क्रीनशॉट था। ब्रूनो और नीना के घर से WiFi नहीं पकड़ता।",
    },
    {
        "title": "📚 पुस्तकालय की किताब का रहस्य",
        "story": "लॉक आर्काइव से एक दुर्लभ पहला संस्करण किताब गायब हो गई। उस हफ्ते केवल तीन लोगों के पास चाबी थी।",
        "clues": [
            "📖 किताब बुधवार दोपहर इन्वेंटरी के दौरान आखिरी बार देखी गई।",
            "🔑 एक्सेस लॉग: माया (बुध 2 बजे), एथन (गुरु 9 बजे), सोफिया (शुक्र 3 बजे)।",
            "📦 सुरक्षा ने शुक्रवार शाम को सोफिया को बड़े बैग के साथ देखा।",
            "💰 किताब शनिवार को सोफिया के ईमेल से ऑनलाइन बिक्री पर दिखी।",
            "🎒 कई गवाहों ने कहा कि सोफिया का बैग असामान्य रूप से भारा था।",
        ],
        "suspects": [
            {"name": "माया",  "desc": "वरिष्ठ पुस्तकालयाध्यक्ष, केवल बुधवार को आई", "emoji": "👩‍🏫"},
            {"name": "एथन",  "desc": "छात्र स्वयंसेवक, गुरुवार सुबह आया", "emoji": "👨‍🎓"},
            {"name": "सोफिया","desc": "शोध सहायक, शुक्रवार को भारा बैग", "emoji": "🎒"},
        ],
        "answer": 2,
        "explanation": "सोफिया के पास शुक्रवार को एक्सेस था, भारा बैग था, और किताब उसके ईमेल से ऑनलाइन दिखी। सभी सबूत सोफिया की ओर इशारा करते हैं।",
    },
]

STORIES_HI = [
    {
        "title": "🌊 समुद्री बचाव",
        "text": (
            "माया प्रवाल भित्ति के पास तैर रही थी जब उसने एक छोटी डॉल्फिन को मछली पकड़ने के जाल में फंसे देखा। "
            "वह दिल धड़काते हुए गोता लगाई और अपने डाइविंग चाकू से सावधानी से रस्सियां काटने लगी। "
            "डॉल्फिन जोर-जोर से छटपटाई लेकिन माया डटी रही, स्थिर हाथों से काम करती रही। "
            "तीन लंबे मिनटों के बाद, आखिरी रस्सी टूट गई। डॉल्फिन ने उसके चारों ओर दो बार चक्कर लगाया, "
            "फिर सुनहरी दोपहर की हवा में ऊंची छलांग लगाई। माया ऊपर आई, आंसू और समुद्र का पानी उसके चेहरे पर मिल गए। "
            "समुद्र तट पर भीड़ तालियां बजाने लगी। माया ने सीखा कि साहस डर के बावजूद काम करने का नाम है।"
        ),
        "questions": [
            ("मछली पकड़ने के जाल में क्या फंसा था?",
             ["समुद्री कछुआ", "डॉल्फिन", "छोटी शार्क", "बड़ी मछली"], 1),
            ("माया ने उसे छुड़ाने के लिए किस औज़ार का इस्तेमाल किया?",
             ["अपने हाथ", "कैंची", "डाइविंग चाकू", "नाव का हुक"], 2),
            ("बचाव में कितना समय लगा?",
             ["एक मिनट", "दो मिनट", "तीन मिनट", "पांच मिनट"], 2),
            ("छूटने के बाद डॉल्फिन ने क्या किया?",
             ["तुरंत तैर गई", "माया पर हमला किया", "दो बार चक्कर लगाया फिर छलांग लगाई", "स्थिर रही"], 2),
            ("कहानी क्या सिखाती है?",
             ["तैरना खतरनाक है", "हमेशा चाकू रखो", "साहस डर के बावजूद काम करने का नाम है", "डॉल्फिन दोस्ताना होती हैं"], 2),
        ],
    },
    {
        "title": "🌋 ज्वालामुखी गांव",
        "text": (
            "जब माउंट करेला गड़गड़ाने लगा, बारह साल के थियो ने अपने गांव को चेतावनी देने दौड़ लगाई। "
            "उसके दादा ने उसे पुराने चेतावनी के संकेत सिखाए थे — सल्फर की सड़ी अंडे जैसी गंध, "
            "पक्षियों की चहचहाहट का न होना, पैरों के नीचे धरती का टूटना। "
            "थियो ने हर दरवाज़े पर दस्तक दी, साठ ग्रामीणों को पहाड़ की राह पर सुरक्षा की ओर ले गया। "
            "उनके पीछे, लावा ने घाटी को धीरे-धीरे एक नारंगी लहर की तरह निगल लिया। "
            "थियो ने पीछे नहीं देखा। उसने बस हर एक इंसान को गिना। साठ। सभी सुरक्षित। "
            "उसके दादा कहते थे: 'ज्ञान तभी शक्तिशाली होता है जब तुम उसे बांटो।'"
        ),
        "questions": [
            ("थियो को चेतावनी के संकेत किसने सिखाए?",
             ["उसके शिक्षक ने", "एक वैज्ञानिक ने", "उसके दादा ने", "उसकी माँ ने"], 2),
            ("थियो ने कितने ग्रामीणों को सुरक्षित किया?",
             ["बीस", "चालीस", "साठ", "सौ"], 2),
            ("इनमें से कौन सा चेतावनी का संकेत नहीं था?",
             ["सड़ी अंडे जैसी गंध", "पक्षियों का न होना", "धरती का टूटना", "भारी बारिश"], 3),
            ("लावा देखने की बजाय थियो ने क्या किया?",
             ["और तेज़ दौड़ा", "फोटो लिए", "हर इंसान को गिना", "रोया"], 2),
            ("दादा की सीख क्या थी?",
             ["खतरे से भागो", "ज्ञान तभी शक्तिशाली होता है जब बांटो", "किसी पर भरोसा मत करो", "पहले खुद को बचाओ"], 1),
        ],
    },
    {
        "title": "🤖 पुस्तकालय में रोबोट",
        "text": (
            "ARIA-7 एक पुस्तकालय रोबोट था जिसने हर किताब पढ़ी थी — सिवाय एक के। "
            "तहखाने में बंद था पुस्तकालय के संस्थापक डॉ. चेन की हस्तलिखित डायरी। "
            "जब बाढ़ ने तहखाने को खतरे में डाला, ARIA-7 ने प्लास्टिक शीट से खुद को वाटरप्रूफ किया "
            "और घुटने तक पानी में उतर गई। उसने नाज़ुक डायरी निकाली, "
            "फिर चार घंटों तक अपने आंतरिक हीट कॉइल से हर पन्ना सुखाया। "
            "उसने इसे एक नई श्रेणी में रखा जो उसने बनाई: 'अमूल्य खज़ाने।' "
            "उसने एक पोस्ट-इट नोट छोड़ा: 'ज्ञान के लिए भीगना उचित है। — ARIA-7'"
        ),
        "questions": [
            ("ARIA-7 ने कौन सी किताब नहीं पढ़ी थी?",
             ["विज्ञान की पाठ्यपुस्तक", "कॉमिक्स का संग्रह", "डॉ. चेन की डायरी", "शब्दकोश"], 2),
            ("ARIA-7 ने खुद को बाढ़ से कैसे बचाया?",
             ["मदद मांगी", "प्लास्टिक शीट इस्तेमाल की", "डाइविंग सूट पहना", "अंदर नहीं गई"], 1),
            ("ARIA-7 ने डायरी के पन्ने कैसे सुखाए?",
             ["हेयर ड्रायर से", "कागज़ के तौलिए से", "धूप में रखकर", "अपने हीट कॉइल से"], 3),
            ("ARIA-7 ने कौन सी नई श्रेणी बनाई?",
             ["दुर्लभ किताबें", "तहखाने के अभिलेखागार", "अमूल्य खज़ाने", "डॉ. चेन संग्रह"], 2),
            ("अगली सुबह ARIA-7 कहाँ मिली?",
             ["तहखाने में", "प्रवेश द्वार पर", "चुपचाप रिचार्ज होते हुए", "पुस्तकालय छोड़ गई थी"], 2),
        ],
    },
    {
        "title": "💪 साहस की परीक्षा",
        "text": (
            "प्रिया हमेशा से सार्वजनिक बोलने से डरती थी — उसकी आवाज़ काँपती, हाथ थरथराते, "
            "दिमाग खाली हो जाता। जब उसकी कक्षा को विज्ञान परियोजनाएं प्रस्तुत करनी थीं, वह बीमार होने का नाटक करने वाली थी। "
            "लेकिन उसके लैब पार्टनर दीप ने एक दिन पहले हाथ तोड़ लिया और प्रस्तुत नहीं कर सका। "
            "प्रिया जानती थी कि उसे अकेले करना होगा। मंच पर खड़े होकर, पहले दस सेकंड आवाज़ काँपी। "
            "फिर उसने पहली पंक्ति में दीप की उत्साहजनक मुस्कान देखी। उसे याद आया: रिसर्च शानदार थी। "
            "विचार उसके थे। वह पूरे आठ मिनट स्पष्ट रूप से बोली। "
            "कक्षा ने खड़े होकर तालियां बजाईं। उसने कभी फिर से मंच से नहीं डरी।"
        ),
        "questions": [
            ("प्रिया को किस चीज़ से डर लगता था?",
             ["मकड़ियों से", "विज्ञान कक्षा से", "सार्वजनिक बोलने से", "शिक्षक से"], 2),
            ("दीप प्रस्तुत क्यों नहीं कर सका?",
             ["बीमार था", "प्रोजेक्ट भूल गया", "छुट्टी पर था", "हाथ टूट गया"], 3),
            ("प्रिया की आवाज़ कितने देर तक काँपी?",
             ["पूरे समय", "एक मिनट", "दस सेकंड", "कभी नहीं"], 2),
            ("प्रिया को शांत होने में किस चीज़ ने मदद की?",
             ["गहरी सांस लेने ने", "दीप की उत्साहजनक मुस्कान देखकर", "छत की तरफ देखकर", "आँखें बंद करके"], 1),
            ("प्रिया का प्रेजेंटेशन कितने समय का था?",
             ["दो मिनट", "पांच मिनट", "आठ मिनट", "बारह मिनट"], 2),
        ],
    },
    {
        "title": "🚀 मंगल अभियान",
        "text": (
            "कमांडर वेई ने मंगल की ओर सात महीने यात्रा की थी जब आपदा आई। "
            "एक सूक्ष्म उल्का ने जहाज़ की जल पुनर्चक्रण प्रणाली को छेद दिया और कीमती पानी तेज़ी से बह रहा था। "
            "मंगल पहुंचने में केवल तीन दिन बचे थे, वेई को एक चुनाव करना था: आपातकालीन पानी पीने के लिए इस्तेमाल करें, "
            "या ज़्यादा गर्म हो रहे नेविगेशन कंप्यूटर को ठंडा करने के लिए। कंप्यूटर के बिना वे मंगल से चूक जाते। "
            "वेई ने कंप्यूटर चुना, फिर दल के लिए बचा पानी एक-एक घूंट प्रतिदिन तय किया। "
            "वे बारह घंटे की ऑक्सीजन बाकी रहते मंगल पर उतरे — प्यासे लेकिन जीवित। "
            "वेई ने सीखा कि कभी-कभी सबसे कठिन फ़ैसले सबसे ज़्यादा जीवन बचाते हैं।"
        ),
        "questions": [
            ("मंगल की यात्रा में अब तक कितना समय बीता था?",
             ["तीन महीने", "पांच महीने", "सात महीने", "नौ महीने"], 2),
            ("जल प्रणाली को क्या नुकसान पहुंचा?",
             ["एक क्षुद्रग्रह", "एक सूक्ष्म उल्का", "एक सौर ज्वाला", "उपकरण की खराबी"], 1),
            ("कमांडर वेई ने आपातकालीन पानी किसके लिए इस्तेमाल किया?",
             ["केवल पीने के लिए", "खाना पकाने के लिए", "नेविगेशन कंप्यूटर ठंडा करने के लिए", "पौधे उगाने के लिए"], 2),
            ("उतरने के समय कितनी ऑक्सीजन बची थी?",
             ["बारह घंटे", "चौबीस घंटे", "दो दिन", "जानकारी नहीं दी"], 0),
            ("कहानी क्या सिखाती है?",
             ["अंतरिक्ष यात्रा खतरनाक है", "हमेशा अतिरिक्त पानी लो", "कठिन फ़ैसले जीवन बचा सकते हैं", "कंप्यूटर इंसानों से ज़रूरी हैं"], 2),
        ],
    },
]

EMOTION_SCENARIOS_HI = [
    {
        "situation": "🏫 तुम्हारे सबसे अच्छे दोस्त ने अपनी जन्मदिन पार्टी में तुम्हें नहीं बुलाया। तुम्हें यह किसी और सहपाठी से पता चला।",
        "question": "तुम सबसे पहले कौन सी भावना महसूस करोगे?",
        "options": ["😄 उनके लिए बस खुशी", "😢 दुख और अकेलापन", "😴 बिल्कुल फर्क नहीं पड़ता", "😤 बेहद गुस्सा"],
        "answer": 1,
        "empathy": "दुख और अकेलापन महसूस करना बिल्कुल स्वाभाविक और सही है। यह दर्शाता है कि तुम्हें दोस्ती की परवाह है। याद रखो — हो सकता है कोई कारण हो जो तुम्हें अभी नहीं पता!",
        "follow_up": "इस स्थिति को संभालने का सबसे अच्छा तरीका क्या है?",
        "fu_options": ["दोस्त को हमेशा के लिए नज़रअंदाज़ करो", "सबको बताओ कि दोस्त बुरा इंसान है", "शांति से दोस्त से बात करो कि तुम कैसा महसूस कर रहे हो", "अकेले रोते रहो और कुछ मत कहो"],
        "fu_answer": 2,
        "fu_lesson": "शांति से और ईमानदारी से बात करना लगभग हमेशा सबसे अच्छा उपाय होता है। यह भावनात्मक परिपक्वता दिखाता है और अक्सर गलतफहमियां जल्दी सुलझ जाती हैं।",
    },
    {
        "situation": "🎓 तुमने परीक्षा के लिए बहुत मेहनत की लेकिन उस छात्र से कम अंक मिले जिसने मुश्किल से पढ़ाई की थी।",
        "question": "तुम कौन सी भावनाओं का मिश्रण महसूस कर सकते हो?",
        "options": ["😊 बस खुश और गर्वित", "😟 निराश और भ्रमित", "😂 मज़ेदार लग रहा है", "😴 बिल्कुल उदासीन"],
        "answer": 1,
        "empathy": "कड़ी मेहनत के बाद भी परिणाम न मिलना निराशाजनक है — यह बिल्कुल समझ में आता है। लेकिन याद रखो — मेहनत असली और स्थायी कौशल बनाती है। एक अंक तुम्हारी क्षमता नहीं बताता!",
        "follow_up": "अपनाने के लिए सबसे अच्छी सोच क्या है?",
        "fu_options": ["हार मान लो — पढ़ाई बेकार है", "सोचो कि पढ़ाई का तरीका कैसे सुधारें", "उस छात्र पर चुपके से गुस्सा करो", "अगली बार नकल करने का फैसला करो"],
        "fu_answer": 1,
        "fu_lesson": "विकास की सोच — सोचना और अपना तरीका बदलना — सबसे शक्तिशाली सीखने का उपकरण है।",
    },
    {
        "situation": "⚽ आखिरी मिनट में तुम्हारी गलती की वजह से टीम एक ज़रूरी मैच हार गई।",
        "question": "तुम सबसे पहले कौन सी भावना महसूस करोगे?",
        "options": ["😎 बिल्कुल ठंडा और बेफिक्र", "😔 अपराध बोध और शर्म", "😄 खुश और लापरवाह", "😤 टीम पर गुस्सा"],
        "answer": 1,
        "empathy": "गलती के बाद अपराध बोध होना दिखाता है कि तुम परवाह करते हो — यह असल में ताकत है! ज़रूरी है कि इसे उत्पादक तरीके से दिशा दो, न कि शर्म बनने दो।",
        "follow_up": "टीम से क्या कहना चाहिए?",
        "fu_options": ["'कोच की गलती है, मेरी नहीं।'", "'माफ करना — अगली बार और मेहनत करूंगा।'", "कुछ मत बोलो और सबसे दूर रहो", "'उन्हें मुझे ज़्यादा पास करना चाहिए था।'"],
        "fu_answer": 1,
        "fu_lesson": "सच्ची माफी और सुधार का वादा विश्वास बनाता है। अपनी गलतियां स्वीकारना भावनात्मक परिपक्वता और असली नेतृत्व की निशानी है।",
    },
    {
        "situation": "🎨 तुमने एक चित्र पर तीन घंटे बिताए, लेकिन जब साझा किया तो कुछ सहपाठी हंसे।",
        "question": "यहाँ कौन सी भावना सबसे ज़्यादा सही है?",
        "options": ["😄 उनकी प्रतिक्रिया से खुश", "😢 शर्मिंदा और आहत", "😴 बिल्कुल बेपरवाह", "😤 केवल शिक्षक पर गुस्सा"],
        "answer": 1,
        "empathy": "तुम्हारी ईमानदार मेहनत का मज़ाक उड़ाया जाना गहरी चोट करता है। लेकिन जो तुमने बनाया उसे साझा करना सच्चा साहस था — वह हिम्मत उनकी राय से कहीं ज़्यादा कीमती है।",
        "follow_up": "सबसे स्वस्थ अगला कदम क्या है?",
        "fu_options": ["कभी कुछ मत बनाओ और साझा करो", "बनाते रहो और सहयोगी लोगों को खोजो", "बदले में कुछ बुरा बनाओ", "दर्द छुपाकर उनके साथ हंसो"],
        "fu_answer": 1,
        "fu_lesson": "बनाते रहो। अपने लोगों को खोजो — जो तुम्हारी अनोखी आवाज़ को प्रोत्साहित करें। हर महान कलाकार को एक बार मज़ाक का सामना करना पड़ा। दृढ़ता कलाकार का सबसे बड़ा हथियार है।",
    },
    {
        "situation": "🤝 एक नया छात्र तुम्हारी कक्षा में आया और पूरे हफ्ते हर रोज़ लंच में अकेला बैठता है।",
        "question": "नया छात्र सबसे ज़्यादा क्या महसूस कर रहा होगा?",
        "options": ["😄 आज़ादी की खुशी", "😔 अकेलापन और चिंता", "😤 सबसे परेशानी", "😴 पूरा आराम और शांति"],
        "answer": 1,
        "empathy": "नए माहौल में अकेलापन बहुत आम है और भारी लग सकता है। वह एक इंसान जो पहल करे, किसी का स्कूल का पूरा अनुभव बदल सकता है।",
        "follow_up": "सबसे सहानुभूतिपूर्ण काम क्या होगा?",
        "fu_options": ["उनके पहल करने का इंतज़ार करो", "शिक्षक से कहो कि उन्हें ज़बरदस्ती किसी ग्रुप में डालें", "जाओ उनके साथ बैठो और अपना परिचय दो", "मान लो कि वे अकेले रहना पसंद करते हैं"],
        "fu_answer": 2,
        "fu_lesson": "सक्रिय सहानुभूति — बिना मांगे पहल करना — सबसे शक्तिशाली सामाजिक कौशलों में से एक है जो तुम विकसित कर सकते हो।",
    },
]

TRIVIA_QUESTIONS_HI = [
    {"q": "🌍 पृथ्वी पर सबसे बड़ा महासागर कौन सा है?",           "opts": ["अटलांटिक", "हिंद", "प्रशांत", "आर्कटिक"],             "ans": 2, "fact": "प्रशांत महासागर पृथ्वी की पूरी सतह का 30% से अधिक है!"},
    {"q": "🔢 15 × 15 कितना होता है?",                           "opts": ["200", "225", "215", "235"],                           "ans": 1, "fact": "15² = 225। 5 पर खत्म होने वाली कोई भी संख्या का वर्ग 25 पर खत्म होता है!"},
    {"q": "🧬 प्रकाश संश्लेषण में पौधे कौन सी गैस अवशोषित करते हैं?", "opts": ["ऑक्सीजन", "नाइट्रोजन", "कार्बन डाइऑक्साइड", "हाइड्रोजन"], "ans": 2, "fact": "पौधे CO₂ लेते हैं और ऑक्सीजन छोड़ते हैं — हमारे बिल्कुल उल्टा!"},
    {"q": "🏛️ गीज़ा के महान पिरामिड कहाँ स्थित हैं?",             "opts": ["मोरक्को", "मिस्र", "सूडान", "लीबिया"],               "ans": 1, "fact": "महान पिरामिड 3,800 साल तक दुनिया की सबसे ऊंची संरचना था!"},
    {"q": "🎵 एक मानक पियानो में कितनी चाबियां होती हैं?",         "opts": ["72", "76", "88", "96"],                               "ans": 2, "fact": "मानक पियानो में 88 चाबियां होती हैं: 52 सफेद और 36 काली!"},
    {"q": "⚡ टेलीफोन का आविष्कार किसे माना जाता है?",             "opts": ["थॉमस एडिसन", "निकोला टेस्ला", "ए.जी. बेल", "मार्कोनी"], "ans": 2, "fact": "बेल ने 10 मार्च 1876 को पहली सफल टेलीफोन कॉल की!"},
    {"q": "🌙 चाँद को पृथ्वी की परिक्रमा करने में कितना समय लगता है?", "opts": ["7 दिन", "14 दिन", "27 दिन", "365 दिन"],            "ans": 2, "fact": "चाँद को 27.3 दिन लगते हैं — इसे साइडरियल महीना कहते हैं!"},
    {"q": "🦈 समुद्र की सबसे तेज़ मछली कौन सी है?",               "opts": ["ग्रेट व्हाइट शार्क", "ब्लूफिन टूना", "सेलफिश", "माही-माही"], "ans": 2, "fact": "सेलफिश 110 km/h तक की गति पकड़ सकती है — अविश्वसनीय!"},
    {"q": "📚 हैरी पॉटर श्रृंखला किसने लिखी?",                     "opts": ["रोअल्ड डाहल", "जे.के. रोलिंग", "सी.एस. लुईस", "फिलिप पुलमैन"], "ans": 1, "fact": "रोलिंग ने एडिनबर्ग के कैफे में हैरी पॉटर की शुरुआत लिखी!"},
    {"q": "🧮 पाई (π) को 2 दशमलव स्थान तक क्या है?",              "opts": ["3.12", "3.41", "3.14", "3.16"],                       "ans": 2, "fact": "Pi (3.14159…) अपरिमेय है — इसके अंक कभी नहीं दोहराते या खत्म नहीं होते!"},
    {"q": "🦋 तितली के जीवन चक्र में कितने चरण होते हैं?",         "opts": ["दो", "तीन", "चार", "पांच"],                           "ans": 2, "fact": "अंडा → कैटरपिलर → क्राइसलिस → तितली — चार अद्भुत चरण!"},
    {"q": "🏔️ दुनिया का सबसे ऊंचा पर्वत कौन सा है?",             "opts": ["K2", "कंचनजंघा", "माउंट एवरेस्ट", "ल्होत्से"],        "ans": 2, "fact": "एवरेस्ट समुद्र तल से 8,848.86 मीटर ऊपर है!"},
    {"q": "🩸 आपके शरीर में खून पंप करने वाला अंग कौन सा है?",    "opts": ["जिगर", "फेफड़े", "दिल", "गुर्दा"],                    "ans": 2, "fact": "आपका दिल हर दिन लगभग 100,000 बार धड़कता है!"},
    {"q": "🌡️ समुद्र तल पर पानी किस तापमान (°C) पर उबलता है?",   "opts": ["90°C", "95°C", "100°C", "105°C"],                    "ans": 2, "fact": "पानी समुद्र तल पर ठीक 100°C पर उबलता है — ऊंचाई पर कम!"},
    {"q": "🔭 सूर्य के अलावा पृथ्वी के सबसे पास का तारा कौन सा है?", "opts": ["सिरियस", "बेटेलज्यूज़", "प्रॉक्सिमा सेंटॉरी", "वेगा"], "ans": 2, "fact": "प्रॉक्सिमा सेंटॉरी 4.24 प्रकाश-वर्ष दूर है — फिर भी बेहद दूर!"},
    {"q": "🌎 ऑस्ट्रेलिया की राजधानी क्या है?",                   "opts": ["सिडनी", "मेलबर्न", "कैनबरा", "ब्रिसबेन"],             "ans": 2, "fact": "कैनबरा को सिडनी और मेलबर्न के बीच समझौते के रूप में चुना गया था!"},
    {"q": "🦴 एक वयस्क इंसान में कितनी हड्डियां होती हैं?",        "opts": ["186", "206", "246", "306"],                           "ans": 1, "fact": "बच्चे 270 हड्डियों के साथ पैदा होते हैं, लेकिन बढ़ने पर कई जुड़ जाती हैं!"},
    {"q": "⚛️ सोने का रासायनिक प्रतीक क्या है?",                  "opts": ["Go", "Gd", "Au", "Ag"],                               "ans": 2, "fact": "Au लैटिन शब्द 'aurum' से आता है जिसका अर्थ 'चमकती सुबह' है!"},
    {"q": "🌋 ज़मीन के अंदर पिघली चट्टान को क्या कहते हैं?",       "opts": ["लावा", "मैग्मा", "इग्नियस", "बेसाल्ट"],              "ans": 1, "fact": "ज़मीन के अंदर मैग्मा, लेकिन बाहर निकलने पर लावा बन जाता है!"},
    {"q": "🎨 तीन प्राथमिक रंग कौन से हैं?",                       "opts": ["लाल, नीला, पीला", "लाल, हरा, नीला", "नारंगी, बैंगनी, हरा", "काला, सफेद, धूसर"], "ans": 0, "fact": "प्राथमिक रंगों को दूसरे रंग मिलाकर नहीं बनाया जा सकता!"},
]

# Builder challenges are language-neutral (visual only) — same for both
BUILDER_CHALLENGES = [
    {
        "title": "🏠 Build a House",
        "title_hi": "🏠 घर बनाओ",
        "category": "Basic Shapes",
        "difficulty": "Easy",
        "target": {(2,4),(3,4),(4,4),(5,4),(6,4),(2,3),(6,3),(2,2),(6,2),(3,1),(4,0),(5,1)},
        "hint": "Start with a rectangular base (5 blocks wide, 3 blocks tall). Then add a triangular roof on top with a peak in the center!",
        "hint_hi": "आयताकार आधार से शुरू करो (5 ब्लॉक चौड़ा, 3 ब्लॉक लंबा)। फिर ऊपर बीच में नुकीली त्रिभुज छत जोड़ो!",
        "grid_size": 8,
        "cell_size": 54,
    },
    {
        "title": "🚀 Launch a Rocket",
        "title_hi": "🚀 रॉकेट बनाओ",
        "category": "Basic Shapes",
        "difficulty": "Easy",
        "target": {(4,0),(3,1),(5,1),(3,2),(4,2),(5,2),(4,3),(3,4),(5,4),(3,5),(5,5),(3,6),(4,6),(5,6)},
        "hint": "Draw a pointy triangle nose at the top. Then a rectangular body going down. Add two fins at the bottom sides!",
        "hint_hi": "ऊपर नुकीली त्रिकोण नाक बनाओ। फिर नीचे आयताकार शरीर बनाओ। नीचे दोनों तरफ पंख जोड़ो!",
        "grid_size": 8,
        "cell_size": 54,
    },
    {
        "title": "❤️ Draw a Heart",
        "title_hi": "❤️ दिल बनाओ",
        "category": "Basic Shapes",
        "difficulty": "Medium",
        "target": {(1,1),(2,0),(3,0),(4,1),(5,0),(6,0),(7,1),(1,2),(7,2),(2,3),(6,3),(3,4),(5,4),(4,5)},
        "hint": "Make two rounded bumps at the top (rows 0-1), then gradually narrow down to a single point at the bottom.",
        "hint_hi": "ऊपर दो गोल उभार बनाओ (पंक्ति 0-1), फिर धीरे-धीरे नीचे एक नुकीले बिंदु तक संकरा करो।",
        "grid_size": 9,
        "cell_size": 50,
    },
    {
        "title": "🌲 Draw a Tree",
        "title_hi": "🌲 पेड़ बनाओ",
        "category": "Basic Shapes",
        "difficulty": "Easy",
        "target": {(4,0),(3,1),(5,1),(2,2),(4,2),(6,2),(3,3),(5,3),(4,3),(4,4),(4,5),(3,5),(5,5)},
        "hint": "Draw a triangle for the leafy top (gets wider going down). Then add a narrow trunk at the bottom!",
        "hint_hi": "पत्तेदार ऊपरी भाग के लिए त्रिकोण बनाओ (नीचे जाते हुए चौड़ा होता है)। फिर नीचे एक संकरा तना जोड़ो!",
        "grid_size": 8,
        "cell_size": 54,
    },
    {
        "title": "🔤 Draw Letter 'T'",
        "title_hi": "🔤 अक्षर 'T' बनाओ",
        "category": "Letters",
        "difficulty": "Easy",
        "target": {(2,0),(3,0),(4,0),(5,0),(6,0),(4,1),(4,2),(4,3),(4,4),(4,5)},
        "hint": "One horizontal line across the top. Then one vertical line down from the center!",
        "hint_hi": "ऊपर एक क्षैतिज रेखा। फिर बीच से एक ऊर्ध्वाधर रेखा नीचे!",
        "grid_size": 8,
        "cell_size": 54,
    },
    {
        "title": "🔤 Draw Letter 'L'",
        "title_hi": "🔤 अक्षर 'L' बनाओ",
        "category": "Letters",
        "difficulty": "Easy",
        "target": {(2,0),(2,1),(2,2),(2,3),(2,4),(2,5),(3,5),(4,5),(5,5)},
        "hint": "One vertical line down the left side. Then one horizontal line along the bottom!",
        "hint_hi": "बाईं तरफ एक ऊर्ध्वाधर रेखा। फिर नीचे एक क्षैतिज रेखा!",
        "grid_size": 8,
        "cell_size": 54,
    },
    {
        "title": "🔢 Draw Number '7'",
        "title_hi": "🔢 अंक '7' बनाओ",
        "category": "Numbers",
        "difficulty": "Easy",
        "target": {(2,0),(3,0),(4,0),(5,0),(6,0),(5,1),(4,2),(4,3),(3,4),(3,5)},
        "hint": "One horizontal line at the top. Then a diagonal line going down from right to left!",
        "hint_hi": "ऊपर एक क्षैतिज रेखा। फिर दाएं से बाएं नीचे जाती तिरछी रेखा!",
        "grid_size": 8,
        "cell_size": 54,
    },
    {
        "title": "😊 Draw a Smiley Face",
        "title_hi": "😊 मुस्कुराता चेहरा बनाओ",
        "category": "Emojis",
        "difficulty": "Medium",
        "target": {(2,1),(5,1),(1,2),(2,2),(5,2),(6,2),(1,3),(6,3),(2,4),(3,4),(4,4),(5,4),(2,5),(5,5)},
        "hint": "Draw a circle outline. Add two dots for eyes near the top. Then a curved smile at the bottom!",
        "hint_hi": "एक गोले की रूपरेखा बनाओ। ऊपर पास में दो बिंदु आँखों के लिए। फिर नीचे एक घुमावदार मुस्कान!",
        "grid_size": 8,
        "cell_size": 54,
    },
    {
        "title": "💎 Draw a Diamond",
        "title_hi": "💎 हीरा बनाओ",
        "category": "Advanced",
        "difficulty": "Medium",
        "target": {(4,0),(3,1),(5,1),(2,2),(6,2),(1,3),(7,3),(2,4),(6,4),(3,5),(5,5),(4,6)},
        "hint": "Start with center point at top. Expand outward going down. At middle row, start narrowing back to a point at bottom!",
        "hint_hi": "ऊपर बीच के बिंदु से शुरू करो। नीचे जाते हुए बाहर फैलाओ। बीच की पंक्ति में वापस नीचे एक बिंदु तक संकरा करो!",
        "grid_size": 8,
        "cell_size": 54,
    },
    {
        "title": "🏁 Draw a Flag",
        "title_hi": "🏁 झंडा बनाओ",
        "category": "Advanced",
        "difficulty": "Medium",
        "target": {(1,0),(1,1),(1,2),(1,3),(1,4),(1,5),(1,6),(2,0),(3,0),(4,0),(5,0),(2,1),(5,1),(2,2),(5,2)},
        "hint": "Vertical pole on the left side (7 cells tall). Then a rectangular flag at the top (4 cells wide, 3 cells tall)!",
        "hint_hi": "बाईं तरफ ऊर्ध्वाधर खंभा (7 ब्लॉक लंबा)। फिर ऊपर आयताकार झंडा (4 ब्लॉक चौड़ा, 3 ब्लॉक लंबा)!",
        "grid_size": 8,
        "cell_size": 54,
    },
]

# ─── CONTENT SELECTORS ───────────────────────────────────────────────────────

def get_mysteries(lang):
    return MYSTERIES_HI if lang == "hi" else MYSTERIES_EN

def get_stories(lang):
    return STORIES_HI if lang == "hi" else STORIES_EN

def get_emotion_scenarios(lang):
    return EMOTION_SCENARIOS_HI if lang == "hi" else EMOTION_SCENARIOS_EN

def get_trivia_questions(lang):
    return TRIVIA_QUESTIONS_HI if lang == "hi" else TRIVIA_QUESTIONS_EN

def get_builder_title(ch, lang):
    return ch.get("title_hi", ch["title"]) if lang == "hi" else ch["title"]

def get_builder_hint(ch, lang):
    return ch.get("hint_hi", ch["hint"]) if lang == "hi" else ch["hint"]

# ─── PERSISTENCE ─────────────────────────────────────────────────────────────

def load_data():
    if os.path.exists(SAVE_FILE):
        try:
            with open(SAVE_FILE) as f:
                return json.load(f)
        except:
            pass
    return {
        "player": "Explorer", "total_xp": 0, "level": 1,
        "badges": [], "streak": 0,
        "scores": {
            g: {"attempts": 0, "best": 0, "last": 0, "wins": 0}
            for g in GAME_SEQUENCE
        },
    }

def save_data(data):
    with open(SAVE_FILE, "w") as f:
        json.dump(data, f, indent=2)

def award_xp(data, amount, badge=None):
    data["total_xp"] += amount
    data["level"] = 1 + data["total_xp"] // 300
    if badge and badge not in data["badges"]:
        data["badges"].append(badge)
    save_data(data)

def level_progress(data):
    xp  = data["total_xp"]
    lvl = data["level"]
    per = 300
    return xp - (lvl - 1) * per, per

# ─── UI HELPERS ──────────────────────────────────────────────────────────────

def mbtn(parent, text, cmd, bg=None, fg=C["white"], font=None,
         padx=10, pady=5, hover=None, width=None):
    if bg is None:    bg = C["b80"]
    if font is None:  font = FT["bodyb"]
    if hover is None: hover = C["b90"]
    kw = dict(text=text, command=cmd, bg=bg, fg=fg, font=font,
              relief="flat", bd=0, padx=padx, pady=pady,
              activebackground=hover, activeforeground=fg, cursor="hand2")
    if width is not None:
        kw["width"] = width
    b = tk.Button(parent, **kw)
    b.bind("<Enter>", lambda e: b.config(bg=hover))
    b.bind("<Leave>", lambda e: b.config(bg=bg))
    return b

def mscroll(parent, bg=C["bg"]):
    wrap = tk.Frame(parent, bg=bg)
    wrap.pack(fill="both", expand=True)
    cv = tk.Canvas(wrap, bg=bg, highlightthickness=0)
    sb = ttk.Scrollbar(wrap, orient="vertical", command=cv.yview)
    cv.configure(yscrollcommand=sb.set)
    sb.pack(side="right", fill="y")
    cv.pack(side="left", fill="both", expand=True)
    inner = tk.Frame(cv, bg=bg)
    wid   = cv.create_window((0, 0), window=inner, anchor="nw")
    inner.bind("<Configure>", lambda e: cv.configure(scrollregion=cv.bbox("all")))
    cv.bind("<Configure>", lambda e: cv.itemconfig(wid, width=e.width))
    def _mw(ev):
        try:
            if cv.winfo_exists():
                cv.yview_scroll(int(-1 * (ev.delta / 120)), "units")
        except:
            pass
    cv.bind("<Enter>",  lambda e: cv.bind_all("<MouseWheel>", _mw))
    cv.bind("<Leave>",  lambda e: cv.unbind_all("<MouseWheel>"))
    return inner, cv

def mbanner(parent, icon, title, subtitle, bg):
    f = tk.Frame(parent, bg=bg, pady=6)
    f.pack(fill="x")
    tk.Frame(f, bg=C["b60"], height=2).pack(fill="x")
    row = tk.Frame(f, bg=bg)
    row.pack(pady=(6, 1))
    tk.Label(row, text=icon,  font=FT["icon_sm"], bg=bg, fg=C["gold"]).pack(side="left")
    tk.Label(row, text=f"  {title}  ", font=FT["head"], bg=bg, fg=C["text"]).pack(side="left")
    tk.Label(row, text=icon,  font=FT["icon_sm"], bg=bg, fg=C["gold"]).pack(side="left")
    if subtitle:
        tk.Label(f, text=subtitle, font=FT["tiny"], bg=bg, fg=C["subtext"]).pack(pady=(1, 0))
    tk.Frame(f, bg=C["b70"], height=1).pack(fill="x", padx=20, pady=(4, 0))

def mxp(parent, cur, tot, col=None, bg=C["bg"], h=10):
    if col is None: col = C["b60"]
    pct = min(cur / max(tot, 1), 1.0)
    tr  = tk.Frame(parent, bg=C["b100"], height=h)
    tr.pack(fill="x", pady=2)
    tr.pack_propagate(False)
    if pct > 0:
        tk.Frame(tr, bg=col, height=h).place(relx=0, rely=0, relwidth=pct, relheight=1)

def mtoast(root, msg, color=C["correct"], dur=2200):
    try:
        t = tk.Toplevel(root)
        t.overrideredirect(True)
        t.attributes("-topmost", True)
        t.configure(bg=color)
        tk.Label(t, text=msg, font=FT["bodyb"], bg=color, fg=C["white"],
                 padx=20, pady=10).pack()
        root.update_idletasks()
        x = root.winfo_x() + root.winfo_width() // 2 - 190
        y = root.winfo_y() + 64
        t.geometry(f"380x44+{x}+{y}")
        root.after(dur, lambda: t.destroy() if t.winfo_exists() else None)
    except:
        pass

def mresult(root, win, score, msg, extra="", on_next=None, on_dash=None):
    try:
        ov = tk.Toplevel(root)
        ov.overrideredirect(True)
        ov.attributes("-topmost", True)
        ov.attributes("-alpha", 0.0)
        root.update_idletasks()
        W, H = 420, 290
        x = root.winfo_x() + (root.winfo_width()  - W) // 2
        y = root.winfo_y() + (root.winfo_height() - H) // 2
        ov.geometry(f"{W}x{H}+{x}+{y}")
        bg = C["b100"] if win else C["bg3"]
        ac = C["gold"] if win else C["b40"]
        card = tk.Frame(ov, bg=bg)
        card.place(relx=0, rely=0, relwidth=1, relheight=1)
        tk.Frame(card, bg=ac, height=4).pack(fill="x")
        tk.Label(card, text="🎉" if win else "💪", font=FT["icon_lg"], bg=bg).pack(pady=(8, 1))
        tk.Label(card, text="AMAZING! 🏆" if win else "GOOD TRY! 💪",
                 font=FT["head"], bg=bg, fg=C["text"]).pack()
        tk.Label(card, text=msg, font=FT["small"], bg=bg, fg=C["b30"]).pack(pady=1)
        if extra:
            tk.Label(card, text=extra, font=FT["tiny"], bg=bg, fg=C["b20"],
                     wraplength=380, justify="center").pack(padx=12, pady=2)
        sf = tk.Frame(card, bg=ac, padx=14, pady=5)
        sf.pack(pady=4)
        tk.Label(sf, text=f"⚡ +{score} XP EARNED", font=FT["score"],
                 bg=ac, fg=C["bg"]).pack()
        br = tk.Frame(card, bg=bg)
        br.pack(pady=8)

        def go_next():
            try: ov.destroy()
            except: pass
            if on_next: root.after(80, on_next)

        def go_dash():
            try: ov.destroy()
            except: pass
            if on_dash: root.after(80, on_dash)

        if on_next:
            mbtn(br, "▶  Next Game", go_next, bg=C["b70"], hover=C["b80"],
                 font=FT["small"], padx=16, pady=7).pack(side="left", padx=5)
        if on_dash:
            mbtn(br, "🏠  Dashboard", go_dash, bg=C["b100"], hover=C["bg3"],
                 font=FT["small"], padx=16, pady=7).pack(side="left", padx=5)
        tk.Frame(card, bg=ac, height=4).pack(fill="x", side="bottom")

        def fade(a=0.0):
            try:
                if ov.winfo_exists() and a < 1.0:
                    ov.attributes("-alpha", min(a + 0.1, 1.0))
                    ov.after(14, fade, a + 0.1)
            except:
                pass
        fade()
        return ov
    except Exception as e:
        print("mresult error:", e)

# ─── MAIN APP ────────────────────────────────────────────────────────────────

class SkillQuest(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("🎮 SkillQuest")
        self.geometry("1024x600")
        self.minsize(800, 480)
        self.configure(bg=C["bg"])
        self.resizable(True, True)
        self.data = load_data()
        self._active_timer = None
        self._current_view = "splash"
        self.lang_code = "en"
        self._build_shell()
        self._splash()

    def _t(self, key):
        return LANG[self.lang_code][key]

    def _toggle_lang(self):
        self.lang_code = "hi" if self.lang_code == "en" else "en"
        for w in self.winfo_children():
            w.destroy()
        self._build_shell()
        view_map = {
            "splash":    self._splash,
            "dash":      self.show_dash,
            "detective": self.show_detective,
            "story":     self.show_story,
            "builder":   self.show_builder,
            "emotion":   self.show_emotion,
            "trivia":    self.show_trivia,
            "progress":  self.show_progress,
        }
        view_map.get(self._current_view, self.show_dash)()

    def _build_shell(self):
        L = LANG[self.lang_code]
        tb = tk.Frame(self, bg=C["b100"], height=34)
        tb.pack(fill="x")
        tb.pack_propagate(False)

        lf = tk.Frame(tb, bg=C["b100"])
        lf.pack(side="left", padx=8)
        tk.Label(lf, text="🎮", font=FT["icon_sm"], bg=C["b100"], fg=C["gold"]).pack(side="left")
        tk.Label(lf, text=f"  {L['app_title']}", font=("Segoe UI", 11, "bold"),
                 bg=C["b100"], fg=C["text"]).pack(side="left")

        lang_btn = tk.Button(
            tb, text=L["lang_btn"],
            font=FT["bodyb"], bg=C["b80"], fg=C["white"],
            relief="flat", bd=0, padx=10, pady=4,
            activebackground=C["b90"], activeforeground=C["white"],
            cursor="hand2", command=self._toggle_lang,
        )
        lang_btn.pack(side="right", padx=8, pady=4)

        self.lbl_xp = tk.Label(tb, text="", font=FT["bodyb"], bg=C["b100"], fg=C["gold"])
        self.lbl_xp.pack(side="right", padx=8)
        self._refresh_top()

        body = tk.Frame(self, bg=C["bg"])
        body.pack(fill="both", expand=True)

        self.sidebar = tk.Frame(body, bg=C["nav"], width=130)
        self.sidebar.pack(fill="y", side="left")
        self.sidebar.pack_propagate(False)

        tk.Label(self.sidebar, text=L["navigate"], font=("Segoe UI", 7, "bold"),
                 bg=C["nav"], fg=C["muted"]).pack(pady=(6, 2), padx=6, anchor="w")

        nav_items = [
            ("🏠", L["nav_dashboard"], self.show_dash,      C["b40"]),
            ("🔍", L["nav_detective"], self.show_detective,  C["b40"]),
            ("📖", L["nav_story"],     self.show_story,      C["b40"]),
            ("🏗️", L["nav_builder"],  self.show_builder,    C["b40"]),
            ("💛", L["nav_emotions"],  self.show_emotion,    C["b40"]),
            ("🧠", L["nav_trivia"],    self.show_trivia,     C["b40"]),
            ("🏅", L["nav_progress"],  self.show_progress,   C["gold"]),
        ]
        for icon, label, cmd, glow in nav_items:
            self._nav(icon, label, cmd, glow)

        self.content = tk.Frame(body, bg=C["bg"])
        self.content.pack(fill="both", expand=True)

    def _nav(self, icon, label, cmd, glow):
        f   = tk.Frame(self.sidebar, bg=C["nav"], cursor="hand2")
        f.pack(fill="x", padx=4, pady=2)
        bar = tk.Frame(f, bg=glow, width=4)
        bar.pack(side="left", fill="y")
        lbl = tk.Label(f, text=f"  {icon}  {label}", font=FT["nav"],
                       bg=C["nav"], fg=C["text"], anchor="w", padx=3, pady=6)
        lbl.pack(side="left", fill="x", expand=True)
        for w in (f, lbl):
            w.bind("<Enter>",    lambda e, a=f, b=lbl: (a.config(bg=C["nav_hl"]), b.config(bg=C["nav_hl"])))
            w.bind("<Leave>",    lambda e, a=f, b=lbl: (a.config(bg=C["nav"]),    b.config(bg=C["nav"])))
            w.bind("<Button-1>", lambda e, c=cmd: c())

    def _clear(self):
        if self._active_timer is not None:
            try: self.after_cancel(self._active_timer)
            except: pass
            self._active_timer = None
        for w in self.content.winfo_children():
            w.destroy()

    def _refresh_top(self):
        d = self.data
        L = LANG[self.lang_code]
        self.lbl_xp.config(
            text=L["topbar"](d['level'], d['total_xp'], len(d['badges']))
        )

    def _goto(self, key):
        idx = GAME_SEQUENCE.index(key)
        nxt = GAME_SEQUENCE[(idx + 1) % len(GAME_SEQUENCE)]
        {
            "detective": self.show_detective,
            "story":     self.show_story,
            "builder":   self.show_builder,
            "emotion":   self.show_emotion,
            "trivia":    self.show_trivia,
        }[nxt]()

    # ── Splash ─────────────────────────────────────────────────────────────

    def _splash(self):
        self._current_view = "splash"
        self._clear()
        L = LANG[self.lang_code]
        f = tk.Frame(self.content, bg=C["bg"])
        f.place(relx=0, rely=0, relwidth=1, relheight=1)

        tk.Label(f, text="🎮", font=FT["icon_xl"], bg=C["bg"], fg=C["gold"]).pack(pady=(16, 2))
        tf = tk.Frame(f, bg=C["bg"])
        tf.pack()
        tk.Label(tf, text="Skill",  font=("Segoe UI", 26, "bold"), bg=C["bg"], fg=C["b30"]).pack(side="left")
        tk.Label(tf, text="Quest",  font=("Segoe UI", 26, "bold"), bg=C["bg"], fg=C["gold"]).pack(side="left")
        tk.Label(f, text=L["splash_tagline"],
                 font=FT["sub"], bg=C["bg"], fg=C["subtext"]).pack(pady=4)

        pf = tk.Frame(f, bg=C["bg"])
        pf.pack(pady=8)
        game_colors = [C["b100"], C["b90"], C["b80"], C["b70"], C["b60"]]
        for (icon, name), bg in zip(L["splash_games"], game_colors):
            c = tk.Frame(pf, bg=bg, padx=8, pady=6,
                         highlightbackground=C["b40"], highlightthickness=1)
            c.pack(side="left", padx=4)
            tk.Label(c, text=icon, font=FT["icon_sm"], bg=bg, fg=C["b20"]).pack()
            tk.Label(c, text=name, font=FT["tiny"],   bg=bg, fg=C["b10"]).pack()

        mbtn(f, L["splash_play"], self.show_dash,
             bg=C["gold"], fg=C["bg2"], hover=C["amber"],
             font=("Segoe UI", 11, "bold"), padx=28, pady=8).pack(pady=12)
        tk.Label(f, text=L["splash_sub"],
                 font=FT["tiny"], bg=C["bg"], fg=C["dim"]).pack()

    # ── Dashboard ──────────────────────────────────────────────────────────

    def show_dash(self):
        self._current_view = "dash"
        self._clear()
        L = LANG[self.lang_code]
        d = self.data
        inner, _ = mscroll(self.content, C["bg"])

        # Hero banner
        hero_border = tk.Frame(inner, bg=C["gold"], padx=2, pady=2)
        hero_border.pack(fill="x", padx=8, pady=(8, 0))
        hero_inner  = tk.Frame(hero_border, bg=C["bg2"])
        hero_inner.pack(fill="both", expand=True)
        tk.Frame(hero_inner, bg=C["gold"], height=3).pack(fill="x")
        hero_body = tk.Frame(hero_inner, bg=C["bg2"], pady=8)
        hero_body.pack(fill="x", padx=12)
        hl = tk.Frame(hero_body, bg=C["bg2"])
        hl.pack(side="left", fill="both", expand=True)
        tk.Label(hl, text=L["dash_welcome"],
                 font=("Segoe UI", 13, "bold"), bg=C["bg2"], fg=C["text"], anchor="w").pack(anchor="w")
        tk.Label(hl, text=L["dash_subtitle"],
                 font=FT["tiny"], bg=C["bg2"], fg=C["b30"], anchor="w").pack(anchor="w", pady=(2, 6))

        lv_pct, lv_tot = level_progress(d)
        xo = tk.Frame(hl, bg=C["bg2"])
        xo.pack(fill="x")
        tk.Label(xo, text=f"⚡ Level {d['level']}",
                 font=FT["smallb"], bg=C["bg2"], fg=C["gold"]).pack(side="left", padx=(0, 6))
        bar_border = tk.Frame(xo, bg=C["b70"], padx=1, pady=1)
        bar_border.pack(side="left", fill="x", expand=True)
        bar_bg = tk.Frame(bar_border, bg=C["bg4"], height=8)
        bar_bg.pack(fill="x")
        bar_bg.pack_propagate(False)
        if lv_pct > 0:
            tk.Frame(bar_bg, bg=C["gold"], height=8).place(
                relx=0, rely=0, relwidth=min(lv_pct / lv_tot, 1.0), relheight=1)
        tk.Label(xo, text=f"  {lv_pct}/{lv_tot} XP",
                 font=FT["tiny"], bg=C["bg2"], fg=C["b40"]).pack(side="left")

        hr_border = tk.Frame(hero_body, bg=C["gold"], padx=2, pady=2)
        hr_border.pack(side="right", padx=(10, 0))
        hr = tk.Frame(hr_border, bg=C["bg3"], padx=12, pady=6)
        hr.pack()
        tk.Label(hr, text="🏆", font=FT["icon_md"], bg=C["bg3"], fg=C["gold"]).pack()
        tk.Label(hr, text=f"{d['total_xp']}",
                 font=("Segoe UI", 14, "bold"), bg=C["bg3"], fg=C["gold"]).pack()
        tk.Label(hr, text=L["dash_total_xp"],
                 font=("Segoe UI", 6, "bold"), bg=C["bg3"], fg=C["b40"]).pack()
        tk.Frame(hero_inner, bg=C["b70"], height=1).pack(fill="x")

        # Stats
        total_plays = sum(v["attempts"] for v in d["scores"].values())
        sl = tk.Frame(inner, bg=C["bg"])
        sl.pack(fill="x", padx=8, pady=(8, 3))
        tk.Frame(sl, bg=C["b60"], width=3, height=14).pack(side="left", fill="y")
        tk.Label(sl, text=L["dash_stats_head"],
                 font=("Segoe UI", 9, "bold"), bg=C["bg"], fg=C["text"]).pack(side="left")

        stat_row = tk.Frame(inner, bg=C["bg"])
        stat_row.pack(fill="x", padx=8, pady=(0, 2))
        stat_data = [
            ("⚡", L["stat_level"],  str(d["level"]),       C["b60"],  C["bg2"]),
            ("🏆", L["stat_xp"],    str(d["total_xp"]),    C["gold"], C["bg2"]),
            ("🎖", L["stat_badges"], str(len(d["badges"])), C["b40"],  C["bg2"]),
            ("🎮", L["stat_games"],  str(total_plays),      C["b50"],  C["bg2"]),
        ]
        for icon, label, val, accent, cbg in stat_data:
            sb_outer = tk.Frame(stat_row, bg=accent, padx=1, pady=1)
            sb_outer.pack(side="left", expand=True, fill="x", padx=3)
            sb = tk.Frame(sb_outer, bg=cbg)
            sb.pack(fill="both", expand=True)
            tk.Frame(sb, bg=accent, height=2).pack(fill="x")
            sb_in = tk.Frame(sb, bg=cbg, padx=8, pady=5)
            sb_in.pack(fill="both", expand=True)
            top = tk.Frame(sb_in, bg=cbg)
            top.pack(anchor="w")
            tk.Label(top, text=icon, font=FT["tiny"], bg=cbg, fg=accent).pack(side="left")
            tk.Label(top, text=f"  {label}", font=("Segoe UI", 7, "bold"),
                     bg=cbg, fg=C["subtext"]).pack(side="left")
            tk.Label(sb_in, text=val,
                     font=("Segoe UI", 16, "bold"), bg=cbg, fg=accent, anchor="w").pack(anchor="w")

        # Game cards
        sl2 = tk.Frame(inner, bg=C["bg"])
        sl2.pack(fill="x", padx=8, pady=(8, 3))
        tk.Frame(sl2, bg=C["b60"], width=3, height=14).pack(side="left", fill="y")
        tk.Label(sl2, text=L["dash_adventure"],
                 font=("Segoe UI", 9, "bold"), bg=C["bg"], fg=C["text"]).pack(side="left")

        CARD_ACCENTS = [C["b50"], C["b40"], C["b60"], C["b30"], C["b70"]]
        CARD_ICONS   = ["🔍","📖","🏗️","💛","🧠"]
        acts = [
            (L["title_detective"],  self.show_detective, "detective", L["tag_detective"]),
            (L["title_story"],      self.show_story,     "story",     L["tag_story"]),
            (L["title_builder"],    self.show_builder,   "builder",   L["tag_builder"]),
            (L["title_emotion"],    self.show_emotion,   "emotion",   L["tag_emotion"]),
            (L["title_trivia"],     self.show_trivia,    "trivia",    L["tag_trivia"]),
        ]
        gf = tk.Frame(inner, bg=C["bg"])
        gf.pack(fill="x", padx=6, pady=(0, 4))
        for col in range(3):
            gf.columnconfigure(col, weight=1)

        for i, (title, cmd, key, tagline) in enumerate(acts):
            col    = i % 3
            row    = i // 3
            accent = CARD_ACCENTS[i]
            icon   = CARD_ICONS[i]
            best   = d["scores"][key]["best"]
            plays  = d["scores"][key]["attempts"]
            wins   = d["scores"][key]["wins"]
            pct    = min(best / 100.0, 1.0)

            card_border = tk.Frame(gf, bg=accent, padx=1, pady=1)
            card_border.grid(row=row, column=col, padx=4, pady=4, sticky="nsew")
            card = tk.Frame(card_border, bg=C["bg2"])
            card.pack(fill="both", expand=True)
            tk.Frame(card, bg=accent, height=3).pack(fill="x")
            hdr = tk.Frame(card, bg=C["bg3"], pady=6)
            hdr.pack(fill="x")
            tk.Label(hdr, text=icon, font=FT["icon_md"], bg=C["bg3"], fg=accent).pack()
            tk.Label(hdr, text=title, font=("Segoe UI", 8, "bold"), bg=C["bg3"], fg=C["text"]).pack(pady=(1,0))
            tk.Frame(card, bg=accent, height=1).pack(fill="x")
            bd = tk.Frame(card, bg=C["bg2"], padx=6, pady=4)
            bd.pack(fill="both", expand=True)
            tk.Label(bd, text=tagline, font=("Segoe UI", 6), bg=C["bg2"], fg=C["b30"],
                     wraplength=160, justify="center").pack(pady=(0, 4))
            st = tk.Frame(bd, bg=C["bg2"])
            st.pack(fill="x")
            for stxt, sval in [(L["card_best"], best), (L["card_wins"], wins), (L["card_plays"], plays)]:
                ms_b = tk.Frame(st, bg=accent, padx=1, pady=1)
                ms_b.pack(side="left", expand=True, fill="x", padx=1)
                ms   = tk.Frame(ms_b, bg=C["bg3"], padx=4, pady=3)
                ms.pack(fill="both", expand=True)
                tk.Label(ms, text=stxt, font=("Segoe UI", 6, "bold"), bg=C["bg3"], fg=C["subtext"]).pack()
                tk.Label(ms, text=str(sval), font=("Segoe UI", 10, "bold"), bg=C["bg3"], fg=accent).pack()
            tk.Frame(bd, bg=C["bg2"], height=4).pack()
            pb_b = tk.Frame(bd, bg=accent, padx=1, pady=1)
            pb_b.pack(fill="x")
            pb   = tk.Frame(pb_b, bg=C["bg4"], height=5)
            pb.pack(fill="x")
            pb.pack_propagate(False)
            if pct > 0:
                tk.Frame(pb, bg=accent, height=5).place(relx=0, rely=0, relwidth=pct, relheight=1)
            btn_b = tk.Frame(bd, bg=accent, padx=1, pady=1)
            btn_b.pack(fill="x", pady=(4, 2))
            mbtn(btn_b, L["btn_play"], cmd, bg=accent, hover=C["b80"],
                 fg=C["white"], font=("Segoe UI", 7, "bold"), padx=6, pady=5).pack(fill="x")

        # Badges
        BICONS = {
            "First Detective":"🔍","Master Detective":"🕵️",
            "Storyteller":"📖","Story Master":"✍️",
            "Builder Rookie":"🏗️","Master Builder":"🏆",
            "Empathy Starter":"💛","Emotion Guru":"🧠",
            "Trivia Star":"🌟","Trivia Master":"🎓",
        }
        if d["badges"]:
            sl3 = tk.Frame(inner, bg=C["bg"])
            sl3.pack(fill="x", padx=8, pady=(6, 3))
            tk.Frame(sl3, bg=C["gold"], width=3, height=14).pack(side="left", fill="y")
            tk.Label(sl3, text=L["dash_badges_head"],
                     font=("Segoe UI", 9, "bold"), bg=C["bg"], fg=C["text"]).pack(side="left")
            shelf_b = tk.Frame(inner, bg=C["b70"], padx=1, pady=1)
            shelf_b.pack(fill="x", padx=8, pady=(0, 2))
            shelf   = tk.Frame(shelf_b, bg=C["bg2"], padx=4, pady=5)
            shelf.pack(fill="both", expand=True)
            badge_accents = [C["b50"], C["b40"], C["b60"], C["b70"], C["b80"]]
            for i, badge in enumerate(d["badges"][-10:]):
                acc  = badge_accents[i % 5]
                bc_b = tk.Frame(shelf, bg=acc, padx=1, pady=1)
                bc_b.pack(side="left", padx=3, pady=1)
                bc   = tk.Frame(bc_b, bg=C["bg3"], padx=7, pady=4)
                bc.pack()
                tk.Frame(bc, bg=acc, height=2).pack(fill="x")
                tk.Label(bc, text=BICONS.get(badge, "🎖"),
                         font=("Segoe UI Emoji", 14), bg=C["bg3"], fg=acc).pack(pady=(2, 0))
                tk.Label(bc, text=badge, font=("Segoe UI", 6), bg=C["bg3"], fg=C["b20"]).pack()
        else:
            es_b = tk.Frame(inner, bg=C["b80"], padx=1, pady=1)
            es_b.pack(fill="x", padx=8, pady=(6, 2))
            es   = tk.Frame(es_b, bg=C["bg2"], padx=10, pady=7)
            es.pack(fill="both", expand=True)
            tk.Label(es, text=L["dash_no_badge"], font=FT["tiny"], bg=C["bg2"], fg=C["subtext"]).pack()

        tk.Frame(inner, bg=C["bg"], height=12).pack()

    # ── Detective ──────────────────────────────────────────────────────────

    def show_detective(self):
        self._current_view = "detective"
        self._clear()
        self._det_run(random.choice(get_mysteries(self.lang_code)))

    def _det_run(self, m):
        L = LANG[self.lang_code]
        self._det_revealed = 0
        self._det_start    = time.time()
        self._det_mystery  = m
        self._det_answered = False

        outer, _ = mscroll(self.content, C["det_d"])
        mbanner(outer, "🔍", L["det_banner"], m["title"], C["det_d"])

        body = tk.Frame(outer, bg=C["det_d"])
        body.pack(fill="both", expand=True, padx=8, pady=4)
        body.columnconfigure(0, weight=1)
        body.columnconfigure(1, weight=2)

        lp = tk.Frame(body, bg=C["det_m"], padx=12, pady=12)
        lp.grid(row=0, column=0, sticky="nsew", padx=(0, 6))

        tk.Label(lp, text=L["det_case_brief"], font=FT["sub"], bg=C["det_m"], fg=C["b30"]).pack(anchor="w")
        tk.Frame(lp, bg=C["b70"], height=2).pack(fill="x", pady=3)
        tk.Label(lp, text=m["story"], font=FT["small"], bg=C["det_m"],
                 fg=C["text"], wraplength=180, justify="left").pack(anchor="w", pady=4)
        tk.Frame(lp, bg=C["b70"], height=2).pack(fill="x", pady=6)

        tk.Label(lp, text=L["det_time"], font=FT["sub"], bg=C["det_m"], fg=C["b30"]).pack()
        self._det_timer_lbl = tk.Label(lp, text="00:00",
                                       font=("Segoe UI", 24, "bold"), bg=C["det_m"], fg=C["gold"])
        self._det_timer_lbl.pack(pady=2)

        tk.Frame(lp, bg=C["b70"], height=2).pack(fill="x", pady=5)
        tk.Label(lp, text=L["det_clues_found"], font=FT["sub"], bg=C["det_m"], fg=C["b30"]).pack()
        self._det_clue_cnt = tk.Label(lp, text="0 / 5",
                                      font=("Segoe UI", 18, "bold"), bg=C["det_m"], fg=C["gold"])
        self._det_clue_cnt.pack(pady=2)
        tk.Label(lp, text=L["det_reveal_tip"], font=FT["tiny"],
                 bg=C["det_m"], fg=C["subtext"], justify="center").pack(pady=4)
        mbtn(lp, L["btn_dashboard"], self.show_dash,
             bg=C["b100"], hover=C["bg3"], font=FT["small"]).pack(fill="x", pady=(10, 0))

        rp = tk.Frame(body, bg=C["det_d"])
        rp.grid(row=0, column=1, sticky="nsew")

        cc = tk.Frame(rp, bg=C["bg3"], highlightbackground=C["b60"], highlightthickness=2,
                      padx=10, pady=8)
        cc.pack(fill="x", pady=(0, 6))
        tk.Label(cc, text=L["det_evidence"], font=FT["sub"], bg=C["bg3"], fg=C["b30"]).pack(anchor="w")
        tk.Frame(cc, bg=C["b60"], height=2).pack(fill="x", pady=3)

        self._det_btns = []
        for i, clue in enumerate(m["clues"]):
            b = tk.Button(
                cc,
                text=L["det_clue_locked"].format(i+1),
                font=FT["body"], bg=C["b90"], fg=C["text"],
                relief="flat", anchor="w", padx=8, pady=7, cursor="hand2",
                activebackground=C["det_m"],
                command=lambda idx=i, c=clue: self._det_reveal(idx, c),
            )
            b.pack(fill="x", pady=2)
            self._det_btns.append(b)

        sc2 = tk.Frame(rp, bg=C["bg3"], highlightbackground=C["b60"], highlightthickness=2,
                       padx=10, pady=8)
        sc2.pack(fill="x")
        tk.Label(sc2, text=L["det_suspects"], font=FT["sub"], bg=C["bg3"], fg=C["b30"]).pack(anchor="w")
        tk.Frame(sc2, bg=C["b60"], height=2).pack(fill="x", pady=3)

        sus_bgs = [C["b90"], C["b80"], C["b70"]]
        for i, sus in enumerate(m["suspects"]):
            rb = tk.Frame(sc2, bg=sus_bgs[i], pady=6, padx=8, cursor="hand2")
            rb.pack(fill="x", pady=2)
            tk.Label(rb, text=f"{sus['emoji']}  {sus['name']}",
                     font=FT["sub"], bg=sus_bgs[i], fg=C["text"]).pack(side="left")
            tk.Label(rb, text=sus["desc"], font=FT["tiny"],
                     bg=sus_bgs[i], fg=C["b20"]).pack(side="left", padx=6)
            mbtn(rb, L["det_accuse"],
                 lambda idx=i: self._det_accuse(idx),
                 bg=C["gold"], fg=C["bg2"], hover=C["amber"],
                 font=FT["smallb"], padx=10, pady=4).pack(side="right", padx=2)

        self._det_tick()

    def _det_tick(self):
        if not self.content.winfo_exists():
            return
        try:
            elapsed = int(time.time() - self._det_start)
            m, s    = divmod(elapsed, 60)
            self._det_timer_lbl.config(text=f"{m:02d}:{s:02d}")
            self._active_timer = self.after(1000, self._det_tick)
        except:
            pass

    def _det_reveal(self, idx, clue):
        L = LANG[self.lang_code]
        b = self._det_btns[idx]
        if "🔒" in b.cget("text"):
            b.config(text=f"  ✅  {clue}", bg=C["det_m"], fg=C["b20"], font=FT["small"])
            self._det_revealed += 1
            self._det_clue_cnt.config(text=f"{self._det_revealed} / 5")
            mtoast(self, L["det_clue_toast"].format(idx+1), C["b80"])

    def _det_accuse(self, idx):
        if self._det_answered:
            return
        self._det_answered = True
        m   = self._det_mystery
        win = (idx == m["answer"])
        el  = int(time.time() - self._det_start)
        score = (self._det_revealed * 10
                 + (50 if win else 0)
                 + (max(0, 60 - el) if win else 0))
        d = self.data
        d["scores"]["detective"]["attempts"] += 1
        d["scores"]["detective"]["last"]      = score
        if score > d["scores"]["detective"]["best"]:
            d["scores"]["detective"]["best"] = score
        if win:
            d["scores"]["detective"]["wins"] += 1
        wins  = d["scores"]["detective"]["wins"]
        badge = ("First Detective" if wins == 1
                 else ("Master Detective" if wins >= 5 else None))
        award_xp(d, score, badge)
        self._refresh_top()
        L   = LANG[self.lang_code]
        msg = L["det_win_msg"] if win else L["det_lose_msg"].format(m['suspects'][m['answer']]['name'])
        mresult(self, win, score, msg, m["explanation"],
                on_next=lambda: self._goto("detective"),
                on_dash=self.show_dash)

    # ── Story ──────────────────────────────────────────────────────────────

    def show_story(self):
        self._current_view = "story"
        self._clear()
        L = LANG[self.lang_code]
        s = random.choice(get_stories(self.lang_code))
        self._story_data  = s
        self._story_q_idx = 0
        self._story_score = 0
        self._story_corr  = 0

        outer = tk.Frame(self.content, bg=C["sto_d"])
        outer.pack(fill="both", expand=True)
        self._story_outer = outer

        mbanner(outer, "📖", L["sto_banner"], s["title"], C["sto_d"])

        sc2 = tk.Frame(outer, bg=C["sto_m"], padx=16, pady=12,
                       highlightbackground=C["b60"], highlightthickness=2)
        sc2.pack(fill="x", padx=12, pady=6)
        tk.Label(sc2, text=L["sto_read_tip"], font=FT["sub"], bg=C["sto_m"], fg=C["b30"]).pack(anchor="w")
        tk.Frame(sc2, bg=C["b60"], height=2).pack(fill="x", pady=4)
        tk.Label(sc2, text=s["text"], font=FT["body"], bg=C["sto_m"],
                 fg=C["text"], wraplength=840, justify="left").pack(anchor="w")
        mbtn(sc2, L["sto_start_btn"],
             lambda: self._story_q(outer),
             bg=C["b70"], hover=C["b80"], fg=C["white"],
             font=FT["sub"], padx=20, pady=10).pack(pady=(8, 0))

    def _story_q(self, outer):
        L = LANG[self.lang_code]
        for w in list(outer.winfo_children())[1:]:
            w.destroy()
        s   = self._story_data
        idx = self._story_q_idx
        if idx >= len(s["questions"]):
            self._story_finish()
            return
        q_text, opts, correct = s["questions"][idx]

        pf = tk.Frame(outer, bg=C["sto_d"])
        pf.pack(fill="x", padx=12, pady=4)
        tk.Label(pf, text=L["sto_question"].format(idx+1, len(s['questions'])),
                 font=FT["bodyb"], bg=C["sto_d"], fg=C["b30"]).pack(anchor="w")
        mxp(pf, idx, len(s["questions"]), C["b70"], C["sto_d"], h=8)

        qc = tk.Frame(outer, bg=C["sto_m"], padx=16, pady=12,
                      highlightbackground=C["b60"], highlightthickness=2)
        qc.pack(fill="x", padx=12, pady=6)
        tk.Label(qc, text=f"❓  {q_text}", font=FT["sub"], bg=C["sto_m"],
                 fg=C["text"], wraplength=800, justify="left").pack(anchor="w", pady=(0, 8))
        for j, opt in enumerate(opts):
            bg = [C["b100"], C["b90"], C["b80"], C["b70"]][j]
            tk.Button(
                qc,
                text=f"  {chr(65+j)}.  {opt}",
                font=FT["body"], bg=bg, fg=C["text"],
                relief="flat", anchor="w", padx=10, pady=8, cursor="hand2",
                activebackground=C["bg3"],
                command=lambda ci=j: self._story_pick(ci, correct, outer),
            ).pack(fill="x", pady=2)

        mbtn(outer, L["btn_dashboard"], self.show_dash,
             bg=C["b100"], hover=C["bg3"], font=FT["small"]).pack(pady=4)

    def _story_pick(self, chosen, correct, outer):
        L = LANG[self.lang_code]
        if chosen == correct:
            self._story_score += 20
            self._story_corr  += 1
            mtoast(self, L["sto_correct"], C["correct"])
        else:
            mtoast(self, L["sto_wrong"].format(chr(65+correct)), C["wrong"])
        self._story_q_idx += 1
        self.after(900, lambda: self._story_q(outer))

    def _story_finish(self):
        L    = LANG[self.lang_code]
        s    = self._story_data
        score = self._story_score
        win  = self._story_corr / len(s["questions"]) >= 0.6
        d    = self.data
        d["scores"]["story"]["attempts"] += 1
        d["scores"]["story"]["last"]      = score
        if score > d["scores"]["story"]["best"]:
            d["scores"]["story"]["best"] = score
        if win:
            d["scores"]["story"]["wins"] += 1
        wins  = d["scores"]["story"]["wins"]
        badge = ("Storyteller" if wins == 1
                 else ("Story Master" if wins >= 5 else None))
        award_xp(d, score, badge)
        self._refresh_top()
        msg   = f"{self._story_corr}/{len(s['questions'])} — {L['sto_win_msg'] if win else L['sto_lose_msg']}"
        extra = ("Amazing comprehension! 🌟" if win else "Keep practising — re-read the story! 💪") if self.lang_code == "en" else ("शानदार समझ! 🌟" if win else "अभ्यास जारी रखो — दोबारा पढ़ो! 💪")
        mresult(self, win, score, msg, extra,
                on_next=lambda: self._goto("story"),
                on_dash=self.show_dash)

    # ── Builder ────────────────────────────────────────────────────────────

    def show_builder(self):
        self._current_view = "builder"
        self._clear()
        self._build_run(random.choice(BUILDER_CHALLENGES))

    def _build_run(self, ch):
        L    = LANG[self.lang_code]
        lang = self.lang_code
        self._build_ch    = ch
        self._build_cells = set()
        self._build_start = time.time()
        self._build_cids  = {}

        gs = ch["grid_size"]
        cs = ch["cell_size"]

        outer = tk.Frame(self.content, bg=C["bld_d"])
        outer.pack(fill="both", expand=True)
        mbanner(outer, "🏗️", L["bld_banner"], get_builder_title(ch, lang), C["bld_d"])

        body = tk.Frame(outer, bg=C["bld_d"])
        body.pack(fill="both", expand=True, padx=8, pady=4)
        body.columnconfigure(0, weight=1)
        body.columnconfigure(1, weight=2)

        lp = tk.Frame(body, bg=C["bld_m"], padx=12, pady=12)
        lp.grid(row=0, column=0, sticky="nsew", padx=(0, 6))

        tk.Label(lp, text=L["bld_goal"], font=FT["sub"], bg=C["bld_m"], fg=C["b30"]).pack(anchor="w")
        tk.Frame(lp, bg=C["b60"], height=2).pack(fill="x", pady=3)
        tk.Label(lp, text=get_builder_hint(ch, lang), font=FT["small"], bg=C["bld_m"],
                 fg=C["text"], wraplength=180, justify="left").pack(anchor="w", pady=4)

        tk.Frame(lp, bg=C["b60"], height=2).pack(fill="x", pady=6)
        tk.Label(lp, text=L["bld_progress"], font=FT["sub"], bg=C["bld_m"], fg=C["b30"]).pack()
        self._build_pct_lbl  = tk.Label(lp, text="0%",
                                        font=("Segoe UI", 22, "bold"), bg=C["bld_m"], fg=C["gold"])
        self._build_pct_lbl.pack(pady=1)
        self._build_cell_lbl = tk.Label(lp, text=L["bld_cells"].format(0, len(ch['target'])),
                                        font=FT["bodyb"], bg=C["bld_m"], fg=C["subtext"])
        self._build_cell_lbl.pack()

        tk.Frame(lp, bg=C["b60"], height=2).pack(fill="x", pady=6)
        mbtn(lp, L["bld_check"], lambda: self._build_check(ch),
             bg=C["b70"], hover=C["b80"], font=FT["sub"], padx=10, pady=8).pack(fill="x", pady=2)
        mbtn(lp, L["bld_reset"], lambda: self._build_clear(ch),
             bg=C["b100"], hover=C["bg3"]).pack(fill="x", pady=2)
        mbtn(lp, L["btn_dashboard"], self.show_dash,
             bg=C["bg2"], hover=C["bg3"]).pack(fill="x", pady=(8, 0))

        rp = tk.Frame(body, bg=C["bld_d"])
        rp.grid(row=0, column=1, sticky="nsew")
        hint_text = "🖱️ Click cells to paint — build the shape!" if lang == "en" else "🖱️ सेल क्लिक करके रंगो — आकार बनाओ!"
        tk.Label(rp, text=hint_text, font=FT["sub"], bg=C["bld_d"], fg=C["b30"]).pack(pady=4)

        cf = tk.Frame(rp, bg=C["bld_d"])
        cf.pack(expand=True)
        self._build_cv = tk.Canvas(cf, width=gs*cs + 2, height=gs*cs + 2,
                                   bg=C["bg2"], highlightthickness=0)
        self._build_cv.pack(padx=6, pady=6)

        for r in range(gs):
            for c in range(gs):
                x1, y1 = c*cs + 1, r*cs + 1
                x2, y2 = x1 + cs - 2, y1 + cs - 2
                is_t   = (c, r) in ch["target"]
                fill   = C["b90"] if not is_t else C["bg3"]
                out    = C["b50"] if is_t else C["b100"]
                rid    = self._build_cv.create_rectangle(
                    x1, y1, x2, y2, fill=fill, outline=out, width=2)
                self._build_cids[(c, r)] = rid

        self._build_cv.bind("<Button-1>",  lambda e: self._build_click(e, ch))
        self._build_cv.bind("<B1-Motion>", lambda e: self._build_click(e, ch))

    def _build_click(self, event, ch):
        L  = LANG[self.lang_code]
        cs = ch["cell_size"]
        gs = ch["grid_size"]
        col = event.x // cs
        row = event.y // cs
        if not (0 <= col < gs and 0 <= row < gs):
            return
        key = (col, row)
        if key in self._build_cells:
            self._build_cells.discard(key)
            is_t = (key in ch["target"])
            self._build_cv.itemconfig(
                self._build_cids[key],
                fill=C["b90"] if not is_t else C["bg3"])
        else:
            self._build_cells.add(key)
            self._build_cv.itemconfig(self._build_cids[key], fill=C["b60"])
        cor = len(self._build_cells & ch["target"])
        pct = int(cor / len(ch["target"]) * 100)
        self._build_pct_lbl.config(text=f"{pct}%")
        self._build_cell_lbl.config(text=L["bld_cells"].format(cor, len(ch['target'])))

    def _build_clear(self, ch):
        L = LANG[self.lang_code]
        self._build_cells.clear()
        for r in range(ch["grid_size"]):
            for c in range(ch["grid_size"]):
                is_t = (c, r) in ch["target"]
                self._build_cv.itemconfig(
                    self._build_cids[(c, r)],
                    fill=C["b90"] if not is_t else C["bg3"])
        self._build_pct_lbl.config(text="0%")
        self._build_cell_lbl.config(text=L["bld_cells"].format(0, len(ch['target'])))

    def _build_check(self, ch):
        cor = self._build_cells & ch["target"]
        wr  = self._build_cells - ch["target"]
        ms  = ch["target"] - self._build_cells
        pct = len(cor) / len(ch["target"])
        win = pct >= 0.75 and len(wr) <= 3

        for k in cor: self._build_cv.itemconfig(self._build_cids[k], fill=C["correct"])
        for k in wr:  self._build_cv.itemconfig(self._build_cids[k], fill=C["wrong"])
        for k in ms:  self._build_cv.itemconfig(self._build_cids[k], fill=C["gold"])

        el    = int(time.time() - self._build_start)
        score = int(pct * 100) + (20 if win else 0) + max(0, 30 - el // 2)
        d     = self.data
        d["scores"]["builder"]["attempts"] += 1
        d["scores"]["builder"]["last"]      = score
        if score > d["scores"]["builder"]["best"]:
            d["scores"]["builder"]["best"] = score
        if win:
            d["scores"]["builder"]["wins"] += 1
        wins  = d["scores"]["builder"]["wins"]
        badge = ("Builder Rookie" if wins == 1
                 else ("Master Builder" if wins >= 5 else None))
        award_xp(d, score, badge)
        self._refresh_top()

        if self.lang_code == "hi":
            msg   = f"{len(cor)}/{len(ch['target'])} ब्लॉक मिलाए! 🏗️"
            extra = f"✅ सही: {len(cor)}   ❌ अतिरिक्त: {len(wr)}   🟡 छूटे: {len(ms)}"
        else:
            msg   = f"Matched {len(cor)}/{len(ch['target'])} cells! 🏗️"
            extra = f"✅ Correct: {len(cor)}   ❌ Extra: {len(wr)}   🟡 Missed: {len(ms)}"
        mresult(self, win, score, msg, extra,
                on_next=lambda: self._goto("builder"),
                on_dash=self.show_dash)

    # ── Emotion ────────────────────────────────────────────────────────────

    def show_emotion(self):
        self._current_view = "emotion"
        self._clear()
        L   = LANG[self.lang_code]
        sc  = random.choice(get_emotion_scenarios(self.lang_code))
        self._emo_sc    = sc
        self._emo_score = 0
        self._emo_phase = 1
        outer = tk.Frame(self.content, bg=C["emo_d"])
        outer.pack(fill="both", expand=True)
        self._emo_outer = outer
        sub = "Understand feelings & build empathy!" if self.lang_code == "en" else "भावनाएं समझो और सहानुभूति बढ़ाओ!"
        mbanner(outer, "💛", L["emo_banner"], sub, C["emo_d"])
        self._emo_render(outer, sc)

    def _emo_render(self, outer, sc):
        L = LANG[self.lang_code]
        for w in list(outer.winfo_children())[1:]:
            w.destroy()

        sit = tk.Frame(outer, bg=C["emo_m"], padx=16, pady=12,
                       highlightbackground=C["b60"], highlightthickness=2)
        sit.pack(fill="x", padx=12, pady=6)
        tk.Label(sit, text=L["emo_scenario"], font=FT["sub"], bg=C["emo_m"], fg=C["b30"]).pack(anchor="w")
        tk.Frame(sit, bg=C["b60"], height=2).pack(fill="x", pady=3)
        tk.Label(sit, text=sc["situation"], font=FT["body"], bg=C["emo_m"],
                 fg=C["text"], wraplength=800, justify="left").pack(anchor="w", pady=4)

        phase   = self._emo_phase
        q_text  = sc["question"]   if phase == 1 else sc["follow_up"]
        opts    = sc["options"]    if phase == 1 else sc["fu_options"]
        correct = sc["answer"]     if phase == 1 else sc["fu_answer"]

        qc = tk.Frame(outer, bg=C["emo_d"], padx=16, pady=10,
                      highlightbackground=C["b60"], highlightthickness=2)
        qc.pack(fill="x", padx=12, pady=4)
        pl = L["emo_phase1_label"] if phase == 1 else L["emo_phase2_label"]
        tk.Label(qc, text=f"{'💭' if phase==1 else '🤔'} {pl}",
                 font=FT["smallb"], bg=C["emo_d"], fg=C["b30"]).pack(anchor="w")
        tk.Label(qc, text=q_text, font=FT["sub"], bg=C["emo_d"],
                 fg=C["text"], wraplength=800, justify="left").pack(anchor="w", pady=6)

        for j, opt in enumerate(opts):
            bg = [C["b100"], C["b90"], C["b80"], C["b70"]][j]
            mbtn(qc, f"  {opt}",
                 lambda ci=j: self._emo_pick(ci, correct, outer, sc),
                 bg=bg, hover=C["bg3"], fg=C["text"],
                 font=FT["body"], padx=16, pady=10).pack(fill="x", pady=3)

        mbtn(outer, L["btn_dashboard"], self.show_dash,
             bg=C["b100"], hover=C["bg3"], font=FT["small"]).pack(pady=4)

    def _emo_pick(self, chosen, correct, outer, sc):
        L = LANG[self.lang_code]
        if chosen == correct:
            self._emo_score += 25
            mtoast(self, L["emo_correct"], C["b70"])
        else:
            not_quite = "💭 Not quite — reflect on this!" if self.lang_code == "en" else "💭 बिल्कुल सही नहीं — इस पर सोचो!"
            mtoast(self, not_quite, C["neutral"])
        if self._emo_phase == 1:
            self._emo_phase = 2
            self.after(1100, lambda: self._emo_phase2(outer, sc))
        else:
            self._emo_finish(sc)

    def _emo_phase2(self, outer, sc):
        L = LANG[self.lang_code]
        for w in list(outer.winfo_children())[1:]:
            w.destroy()
        mc = tk.Frame(outer, bg=C["emo_m"], padx=16, pady=12,
                      highlightbackground=C["gold"], highlightthickness=2)
        mc.pack(fill="x", padx=12, pady=6)
        tk.Label(mc, text=L["emo_insight"], font=FT["sub"], bg=C["emo_m"], fg=C["gold"]).pack(anchor="w")
        tk.Frame(mc, bg=C["gold"], height=2).pack(fill="x", pady=3)
        tk.Label(mc, text=sc["empathy"], font=FT["body"], bg=C["emo_m"],
                 fg=C["text"], wraplength=800, justify="left").pack(anchor="w", pady=4)
        mbtn(mc, L["emo_phase2_btn"],
             lambda: self._emo_render(outer, sc),
             bg=C["b70"], hover=C["b80"], font=FT["sub"],
             padx=16, pady=9).pack(pady=(8, 0))

    def _emo_finish(self, sc):
        score = self._emo_score
        win   = score >= 25
        d     = self.data
        d["scores"]["emotion"]["attempts"] += 1
        d["scores"]["emotion"]["last"]      = score
        if score > d["scores"]["emotion"]["best"]:
            d["scores"]["emotion"]["best"] = score
        if win:
            d["scores"]["emotion"]["wins"] += 1
        wins  = d["scores"]["emotion"]["wins"]
        badge = ("Empathy Starter" if wins == 1
                 else ("Emotion Guru" if wins >= 5 else None))
        award_xp(d, score, badge)
        self._refresh_top()
        if self.lang_code == "hi":
            msg = f"आपने भावनाओं में {score}/50 अंक पाए! 💛"
        else:
            msg = f"You scored {score}/50 on emotions! 💛"
        mresult(self, win, score, msg, sc["fu_lesson"],
                on_next=lambda: self._goto("emotion"),
                on_dash=self.show_dash)

    # ── Trivia ─────────────────────────────────────────────────────────────

    def show_trivia(self):
        self._current_view = "trivia"
        self._clear()
        L = LANG[self.lang_code]
        pool = get_trivia_questions(self.lang_code)
        self._tri_qs    = random.sample(pool, min(8, len(pool)))
        self._tri_idx   = 0
        self._tri_score = 0
        self._tri_corr  = 0
        self._tri_tid   = None

        outer = tk.Frame(self.content, bg=C["tri_d"])
        outer.pack(fill="both", expand=True)
        self._tri_outer = outer
        sub = "Test your knowledge!" if self.lang_code == "en" else "अपना ज्ञान जांचो!"
        mbanner(outer, "🧠", L["tri_banner"], sub, C["tri_d"])
        self._tri_render(outer)

    def _tri_render(self, outer):
        L = LANG[self.lang_code]
        if not outer.winfo_exists():
            return
        for w in list(outer.winfo_children())[1:]:
            w.destroy()
        if self._tri_idx >= len(self._tri_qs):
            self._tri_finish()
            return

        q   = self._tri_qs[self._tri_idx]
        tot = len(self._tri_qs)

        pf = tk.Frame(outer, bg=C["tri_d"])
        pf.pack(fill="x", padx=12, pady=4)
        score_txt = f"Q{self._tri_idx+1}/{tot}  •  Score: {self._tri_score}" if self.lang_code == "en" else f"प्र{self._tri_idx+1}/{tot}  •  अंक: {self._tri_score}"
        tk.Label(pf, text=score_txt, font=FT["bodyb"], bg=C["tri_d"], fg=C["b30"]).pack(anchor="w")
        mxp(pf, self._tri_idx, tot, C["b60"], C["tri_d"], h=8)

        self._tri_time_left = 15
        tf = tk.Frame(outer, bg=C["tri_d"])
        tf.pack(fill="x", padx=12)
        self._tri_tlbl = tk.Label(tf, text="⏱️ 15s",
                                  font=FT["timer"], bg=C["tri_d"], fg=C["gold"])
        self._tri_tlbl.pack(anchor="e")
        self._tri_tick(outer)

        qc = tk.Frame(outer, bg=C["tri_m"], padx=16, pady=12,
                      highlightbackground=C["b60"], highlightthickness=2)
        qc.pack(fill="x", padx=12, pady=6)
        tk.Label(qc, text=q["q"], font=FT["sub"], bg=C["tri_m"],
                 fg=C["text"], wraplength=800, justify="left").pack(anchor="w", pady=(0, 8))

        for j, opt in enumerate(q["opts"]):
            bg = [C["b100"], C["b90"], C["b80"], C["b70"]][j]
            tk.Button(
                qc,
                text=f"  {chr(65+j)}.  {opt}",
                font=FT["body"], bg=bg, fg=C["text"],
                relief="flat", anchor="w", padx=10, pady=8, cursor="hand2",
                activebackground=C["bg3"],
                command=lambda ci=j: self._tri_pick(ci, q, outer),
            ).pack(fill="x", pady=2)

        mbtn(outer, L["btn_dashboard"], self.show_dash,
             bg=C["b100"], hover=C["bg3"], font=FT["small"]).pack(pady=4)

    def _tri_tick(self, outer):
        L = LANG[self.lang_code]
        try:
            if not self.content.winfo_exists():
                return
            self._tri_tlbl.config(text=f"⏱️ {self._tri_time_left}s")
            if self._tri_time_left <= 0:
                mtoast(self, L["tri_timeout"], C["neutral"])
                self._tri_idx += 1
                self.after(700, lambda: self._tri_render(outer) if outer.winfo_exists() else None)
            else:
                self._tri_time_left -= 1
                self._tri_tid = self.after(1000, lambda: self._tri_tick(outer))
        except:
            pass

    def _tri_pick(self, chosen, q, outer):
        L = LANG[self.lang_code]
        if self._tri_tid is not None:
            try: self.after_cancel(self._tri_tid)
            except: pass
            self._tri_tid = None
        if chosen == q["ans"]:
            self._tri_score += 10
            self._tri_corr  += 1
            mtoast(self, L["tri_correct"].format(q['fact']), C["correct"], dur=2800)
        else:
            mtoast(self, L["tri_wrong"].format(q['opts'][q['ans']]), C["wrong"], dur=2400)
        self._tri_idx += 1
        self.after(1900, lambda: self._tri_render(outer) if outer.winfo_exists() else None)

    def _tri_finish(self):
        L     = LANG[self.lang_code]
        tot   = len(self._tri_qs)
        score = self._tri_score
        pct   = self._tri_corr / tot
        win   = pct >= 0.5
        d     = self.data
        d["scores"]["trivia"]["attempts"] += 1
        d["scores"]["trivia"]["last"]      = score
        if score > d["scores"]["trivia"]["best"]:
            d["scores"]["trivia"]["best"] = score
        if win:
            d["scores"]["trivia"]["wins"] += 1
        wins  = d["scores"]["trivia"]["wins"]
        badge = ("Trivia Star" if wins == 1
                 else ("Trivia Master" if wins >= 5 else None))
        award_xp(d, score, badge)
        self._refresh_top()
        msg   = L["tri_result"].format(self._tri_corr, tot)
        extra = (L["tri_genius"] if pct >= 0.8
                 else (L["tri_great"] if pct >= 0.5
                       else L["tri_keep"]))
        mresult(self, win, score, msg, extra,
                on_next=lambda: self._goto("trivia"),
                on_dash=self.show_dash)

    # ── Progress ───────────────────────────────────────────────────────────

    def show_progress(self):
        self._current_view = "progress"
        self._clear()
        L     = LANG[self.lang_code]
        d     = self.data
        inner, _ = mscroll(self.content, C["bg"])
        mbanner(inner, "🏅", L["prog_banner"], L["prog_subtitle"], C["b100"])

        sr = tk.Frame(inner, bg=C["bg"], pady=8)
        sr.pack(fill="x", padx=12)
        lv_pct, lv_tot = level_progress(d)
        for icon, lbl, val, bg in [
            ("⚡", L["prog_level"],       d["level"],       C["b80"]),
            ("🏆", L["prog_total_xp"],    d["total_xp"],    C["b90"]),
            ("🎖", L["prog_badges"],      len(d["badges"]), C["b100"]),
            ("🔄", L["prog_total_games"], sum(v["attempts"] for v in d["scores"].values()), C["bg3"]),
        ]:
            sf = tk.Frame(sr, bg=bg, padx=12, pady=12)
            sf.pack(side="left", padx=6, expand=True, fill="x")
            tk.Label(sf, text=icon, font=FT["icon_md"], bg=bg, fg=C["b20"]).pack()
            tk.Label(sf, text=lbl,  font=FT["tiny"],   bg=bg, fg=C["b20"]).pack()
            tk.Label(sf, text=str(val), font=("Segoe UI", 22, "bold"), bg=bg, fg=C["gold"]).pack()

        xpc = tk.Frame(inner, bg=C["bg3"], padx=16, pady=10,
                       highlightbackground=C["gold"], highlightthickness=2)
        xpc.pack(fill="x", padx=12, pady=6)
        tk.Label(xpc, text=L["prog_xp_label"](d['level']),
                 font=FT["sub"], bg=C["bg3"], fg=C["gold"]).pack(anchor="w")
        mxp(xpc, lv_pct, lv_tot, C["b60"], C["bg3"], h=14)
        tk.Label(xpc, text=f"{lv_pct} / {lv_tot} XP",
                 font=FT["tiny"], bg=C["bg3"], fg=C["subtext"]).pack(anchor="e")

        tk.Label(inner, text=L["prog_per_game"], font=FT["head"],
                 bg=C["bg"], fg=C["text"], anchor="w").pack(fill="x", padx=12, pady=(10, 4))

        game_info = [
            ("detective", L["game_labels"]["detective"][2], C["det_d"], C["b60"]),
            ("story",     L["game_labels"]["story"][2],     C["sto_d"], C["b50"]),
            ("builder",   L["game_labels"]["builder"][2],   C["bld_d"], C["b40"]),
            ("emotion",   L["game_labels"]["emotion"][2],   C["emo_d"], C["b50"]),
            ("trivia",    L["game_labels"]["trivia"][2],    C["tri_d"], C["b60"]),
        ]
        for key, lbl, dark, glow in game_info:
            sc2  = d["scores"][key]
            card = tk.Frame(inner, bg=dark, padx=16, pady=10,
                            highlightbackground=glow, highlightthickness=2)
            card.pack(fill="x", padx=12, pady=3)
            tk.Label(card, text=lbl, font=FT["sub"], bg=dark, fg=glow).pack(anchor="w")
            tk.Frame(card, bg=glow, height=2).pack(fill="x", pady=3)
            ir = tk.Frame(card, bg=dark)
            ir.pack(fill="x")
            for ll, vv in [(L["prog_attempts"], sc2["attempts"]),
                           (L["prog_best"],     sc2["best"]),
                           (L["prog_last"],     sc2["last"]),
                           (L["prog_wins"],     sc2["wins"])]:
                ff = tk.Frame(ir, bg=dark, padx=10, pady=4)
                ff.pack(side="left", expand=True)
                tk.Label(ff, text=ll, font=FT["tiny"], bg=dark, fg=glow).pack()
                tk.Label(ff, text=str(vv), font=("Segoe UI", 16, "bold"), bg=dark, fg=C["gold"]).pack()
            mxp(card, sc2["best"], 100, glow, dark, h=7)

        BICONS = {
            "First Detective":"🔍","Master Detective":"🕵️",
            "Storyteller":"📖","Story Master":"✍️",
            "Builder Rookie":"🏗️","Master Builder":"🏆",
            "Empathy Starter":"💛","Emotion Guru":"🧠",
            "Trivia Star":"🌟","Trivia Master":"🎓",
        }
        if d["badges"]:
            tk.Label(inner, text=L["prog_all_badges"], font=FT["head"],
                     bg=C["bg"], fg=C["text"], anchor="w").pack(fill="x", padx=12, pady=(10, 4))
            bg2 = [C["b100"], C["b90"], C["bg3"], C["b80"], C["b70"]]
            gl2 = [C["b40"],  C["b30"], C["b50"], C["b40"], C["b30"]]
            br  = tk.Frame(inner, bg=C["bg"])
            br.pack(fill="x", padx=12, pady=3)
            for i, badge in enumerate(d["badges"]):
                bc = tk.Frame(br, bg=bg2[i % 5], padx=12, pady=8,
                              highlightbackground=gl2[i % 5], highlightthickness=2)
                bc.pack(side="left", padx=4, pady=2)
                tk.Label(bc, text=BICONS.get(badge, "🎖"),
                         font=FT["badge"], bg=bg2[i % 5]).pack()
                tk.Label(bc, text=badge, font=FT["tiny"], bg=bg2[i % 5], fg=C["text"]).pack()
        else:
            tk.Label(inner, text=L["prog_no_badge"],
                     font=FT["sub"], bg=C["bg"], fg=C["subtext"]).pack(pady=14)

        mbtn(inner, L["back_dash"], self.show_dash,
             bg=C["b70"], hover=C["b80"], font=FT["sub"],
             padx=22, pady=10).pack(pady=12)
        tk.Frame(inner, bg=C["bg"], height=20).pack()


if __name__ == "__main__":
    app = SkillQuest()
    app.mainloop()