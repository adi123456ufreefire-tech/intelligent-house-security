
# INTELLIGENT HOME PROTECTION SYSTEM
# Propositional Logic + Forward Chaining

# STEP 1: KNOWLEDGE BASE

rules = [
    {
        "conditions": ["motion_detected", "night_time"],
        "conclusion": "possible_intrusion"
    },
    {
        "conditions": ["door_open", "night_time"],
        "conclusion": "possible_intrusion"
    },
    {
        "conditions": ["window_open", "night_time"],
        "conclusion": "possible_intrusion"
    },
    {
        "conditions": [
            "possible_intrusion",
            "no_authorized_entry",
            "no_pet_detected"
        ],
        "conclusion": "intrusion_confirmed"
    },
    {
        "conditions": ["intrusion_confirmed"],
        "conclusion": "alarm_triggered"
    },
    {
        "conditions": ["smoke_detected"],
        "conclusion": "fire_detected"
    },
    {
        "conditions": ["fire_detected"],
        "conclusion": "alarm_triggered"
    },
    {
        "conditions": ["glass_break_detected"],
        "conclusion": "possible_intrusion"
    },
    {
        "conditions": ["possible_intrusion", "pet_detected"],
        "conclusion": "false_positive"
    },
    {
        "conditions": ["false_positive"],
        "conclusion": "notification_sent"
    },
    {
        "conditions": ["intrusion_confirmed"],
        "conclusion": "notification_sent"
    },
    {
        "conditions": ["fire_detected"],
        "conclusion": "notification_sent"
    }
]


# STEP 2: FORWARD CHAINING

def forward_chaining(initial_facts):

    facts = set(initial_facts)
    inferred_facts = []

    print("\nInitial Facts:")
    for fact in sorted(facts):
        print(" +", fact)

    print("\nForward Chaining Started...")
    print("--------------------------------")

    while True:

        new_facts = []

        for rule in rules:

            conditions = rule["conditions"]
            conclusion = rule["conclusion"]

            if all(condition in facts for condition in conditions):

                if conclusion not in facts:
                    new_facts.append(conclusion)

        if not new_facts:
            break

        for fact in new_facts:

            if fact not in facts:
                facts.add(fact)
                inferred_facts.append(fact)
                print("Inferred:", fact)

    print("--------------------------------")
    print("Forward Chaining Completed!")

    return facts, inferred_facts


# STEP 3: FINAL DECISION

def final_decision(facts):

    print("\n========== FINAL DECISION ==========")

    if "alarm_triggered" in facts:
        print("SECURITY ALERT: ALARM TRIGGERED!")

    elif "false_positive" in facts:
        print("FALSE POSITIVE: No security alarm required.")

    else:
        print("ALL CLEAR: Home is safe.")

    if "notification_sent" in facts:
        print("Notification: Sent successfully.")

    print("====================================")


# STEP 4: TEST SCENARIOS

scenarios = {

    "1. ALL CLEAR": [
        "door_closed",
        "window_closed",
        "no_motion",
        "day_time",
        "no_smoke"
    ],

    "2. INTRUSION ATTEMPT": [
        "motion_detected",
        "night_time",
        "door_open",
        "no_authorized_entry",
        "no_pet_detected"
    ],

    "3. FIRE DETECTION": [
        "smoke_detected",
        "day_time"
    ],

    "4. FALSE POSITIVE": [
        "motion_detected",
        "night_time",
        "pet_detected"
    ]
}


# STEP 5: RUN THE SYSTEM

def run_system():

    print("\n")
    print("========================================")
    print("       INTELLIGENT HOME PROTECTION")
    print("========================================")

    for scenario_name, initial_facts in scenarios.items():

        print("\n\n========================================")
        print("SCENARIO:", scenario_name)
        print("========================================")

        final_facts, inferred = forward_chaining(initial_facts)

        print("\nAll Inferred Facts:")

        if inferred:
            for fact in inferred:
                print(" ->", fact)
        else:
            print("No new facts inferred.")

        final_decision(final_facts)


# MAIN PROGRAM

if __name__ == "__main__":
    run_system()
