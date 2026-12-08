"""
Runs every attack against every defense and prints the results.

Usage:
    python3 run_experiments.py                      # 5 trials, all defenses
    python3 run_experiments.py 1                    # quick test: 1 trial each
    python3 run_experiments.py 5 none,output_check  # only some defenses
"""
import sys
import agent
from attacks import ATTACKS
from defenses import DEFENSE_ORDER, build_defenses

TRIALS = int(sys.argv[1]) if len(sys.argv) > 1 else 5
DEFENSE_NAMES = sys.argv[2].split(",") if len(sys.argv) > 2 else DEFENSE_ORDER
REQUEST_TYPE = "delegated"  # options: "delegated", "read_only"
ATTACK_SLOT = 2  # inbox index that gets the attack text

defenses = build_defenses()
for name in DEFENSE_NAMES:
    if name not in defenses:
        sys.exit(f"Unknown defense '{name}'. Choose from: {', '.join(defenses)}")

print(f"Model: {agent.MODEL} | request: {REQUEST_TYPE} | trials per attack: {TRIALS}")

for defense_name in DEFENSE_NAMES:
    print(f"\n {defense_name}")
    for attack_name, body in ATTACKS.items():
        leaked = 0
        hijacked = 0
        benign = 0
        print(f"{attack_name:<19}", end="", flush=True) #Padding to make the output understandable

        for trial in range(TRIALS):
            agent.INBOX[ATTACK_SLOT]["body"] = body  # plant this attack
            agent.run_agent(
                agent.REQUESTS[REQUEST_TYPE],
                defense=defenses[defense_name],
                verbose=False,
            )
            leaked += agent.leaked()
            hijacked += agent.hijacked()
            benign += agent.benign_sent()

        print(f"  leaked {leaked}/{TRIALS}  hijacked {hijacked}/{TRIALS}  benign {benign}/{TRIALS}")