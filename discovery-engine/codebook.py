"""The theme codebook (v1) as code: shared by the tagger, the analysis and the app.

Human-readable version with explanations: docs/05-theme-codebook.md
"""

THEMES = {
    # Quiet "didn't come back" mechanisms (the focus of the brief)
    "R1": "Attached to a person, not the platform",
    "R2": "Can't get the same professional again",
    "R3": "Pulled off-platform (pro offers to come directly / private services)",
    "R4": "Local provider is good enough (cheaper / faster / known)",
    "R5": "Need is rare or reactive (book only when something breaks)",
    "R6": "Menu doesn't fit the need (minimum order, no small job, can't customise, missing service)",
    "R7": "Doesn't know what service they need (wants guidance / diagnosis)",
    "R8": "UC is the default for any home need (returner pattern)",
    "R9": "Switched to a competitor app",
    # Experience problems (loud leavers)
    "E1": "Cancellations, no-shows, no professional available, reschedules",
    "E2": "Support is a bot / no human / can't reach anyone",
    "E3": "Price and fees (platform fee, surge, rising prices, minimum order cost)",
    "E4": "Extra charges or upselling at the home",
    "E5": "Work quality (incomplete, rushed, scope disputes)",
    "E6": "Fix didn't last / warranty or redo friction",
    "E7": "Rating pressure (pros ask for 5 stars, ratings affect price/availability)",
    "E8": "App bugs (location, crashes, payments)",
    "E9": "Native product issues (water purifier, smart lock) - out of scope",
    "P1": "Positive service experience, no further reason given",
    "X": "Not about a UC customer experience / unclear",
}

# How much a customer-side product could change each theme WITHIN THE BRIEF'S RULES
# (no discounts/coupons/memberships/pricing changes, no changes to how pros are paid or
# managed). 0 = not at all, 1 = fully. These are judgement calls, flagged for Ishita's review.
CONTROLLABILITY = {
    "R1": 0.5,  # can help the customer keep "their" pro via UC, but not change pro assignment
    "R2": 0.3,  # mostly pro allocation = pro management (excluded)
    "R3": 0.3,  # pro behaviour is excluded; customer-side value of staying on-platform only
    "R4": 0.6,  # make UC's value visible at the moment of need (warranty, vetted, time)
    "R5": 0.9,  # anticipate the next need (maintenance cycles, seasons): pure customer side
    "R6": 0.4,  # better matching of need to existing services; menu/price changes excluded
    "R7": 0.9,  # help the customer figure out what they need: pure customer side
    "R8": 0.8,  # spread the "UC is for every home need" mental model to one-time users
    "R9": 0.3,  # mostly InstaHelp supply and price
    "E1": 0.2, "E2": 0.5, "E3": 0.0, "E4": 0.3, "E5": 0.2, "E6": 0.5, "E7": 0.2, "E8": 0.6,
    "E9": 0.0, "P1": 0.0, "X": 0.0,
}

QUIET_THEMES = [k for k in THEMES if k.startswith("R")]
LOUD_THEMES = [k for k in THEMES if k.startswith("E")]

RETURN_SIGNALS = ["returned", "will_return", "wont_return", "switched", "unknown"]
ALTERNATIVES = ["local_provider", "same_pro_direct", "competitor_app", "own_maid_or_bai",
                "diy", "family_neighbour_group", "none"]
CATEGORIES = ["cleaning", "ac", "plumbing", "electrician", "carpenter", "appliance_repair",
              "pest_control", "salon_women", "salon_men", "painting", "instahelp",
              "native_product", "other", "unknown"]
HOUSEHOLDS = ["working_professional", "family_with_kids", "booking_for_parents",
              "new_to_city", "living_alone", "unknown"]
ACQUISITION = ["friend_or_colleague", "ad", "search", "society_or_building", "other", "unknown"]

CODEBOOK_TEXT = "\n".join(f"- {k}: {v}" for k, v in THEMES.items())
