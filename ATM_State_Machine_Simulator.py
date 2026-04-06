# ATM_State_Machine_Simulator.py
# CSC505 Module 8 Portfolio Project
# Student: Stacey Freeman
# Matches: Idle → Authenticating → Authenticated → Selecting Transaction
#          → Withdrawing → back to Idle
#          OR → Rejected after 3 bad PINs
#          OR → Account Closed if balance reaches zero

# ── State definitions ─────────────────────────────────────────────────────────
states = {
    "Idle":                  "Waiting for card insertion...",
    "Authenticating":        "Please enter your PIN.",
    "Authenticated":         "Authentication successful. Select a transaction.",
    "Selecting_Transaction": "Choose: (W)ithdraw or (B)alance inquiry.",
    "Withdrawing":           "Dispensing cash...",
    "Rejected":              "Access denied — card has been rejected.",
    "Account_Closed":        "Account closed. Session ended."
}

MAX_ATTEMPTS   = 3      # maximum incorrect PIN attempts before rejection
CORRECT_PIN    = "1234" # simulated PIN (in a real ATM this would be encrypted)


def atm_run():
    """Main ATM state machine loop."""

    # ── Session variables ──────────────────────────────────────────────────────
    current     = "Idle"
    error_count = 0       # tracks failed PIN attempts this session
    balance     = 500.00  # simulated account balance in dollars

    print("=" * 50)
    print("   ATM State Machine Simulator")
    print("   CSC505 Portfolio Project — Stacey Freeman")
    print("=" * 50)
    print(f"\n[STATE] {current}: {states[current]}\n")

    # ── State machine loop ─────────────────────────────────────────────────────
    while current != "Account_Closed":

        # ── IDLE: waiting for card ─────────────────────────────────────────────
        if current == "Idle":
            input("  Insert card and press Enter...")
            print("\n  Event: InsertCard")
            current = "Authenticating"
            error_count = 0  # reset error counter for new session
            print(f"\n[STATE] {current}: {states[current]}\n")

        # ── AUTHENTICATING: check PIN ──────────────────────────────────────────
        elif current == "Authenticating":
            pin = input("  Enter PIN: ")

            # Event: CheckPin [correct PIN]
            if pin == CORRECT_PIN:
                print("  Event: CheckPin [correct PIN] / reset error counter")
                error_count = 0
                current = "Authenticated"
                print(f"\n[STATE] {current}: {states[current]}\n")

            # Event: CheckPin [incorrect PIN]
            else:
                error_count += 1
                print(f"  Event: CheckPin [incorrect PIN] / increment error counter")
                print(f"  Action: Error count = {error_count}/{MAX_ATTEMPTS}")

                # Guard: error counter exceeds limit → Rejected
                if error_count >= MAX_ATTEMPTS:
                    print(f"  Guard: [error counter > {MAX_ATTEMPTS}] / reject user — exceed limit")
                    current = "Rejected"
                    print(f"\n[STATE] {current}: {states[current]}\n")
                else:
                    print(f"  Guard: [error counter <= {MAX_ATTEMPTS}] / try again")
                    print("  Returning to Authenticating state...\n")
                    # stays in Authenticating

        # ── AUTHENTICATED: move to transaction selection ───────────────────────
        elif current == "Authenticated":
            print("  Event: AuthenticationSuccess")
            current = "Selecting_Transaction"
            print(f"\n[STATE] {current}: {states[current]}\n")

        # ── SELECTING TRANSACTION ─────────────────────────────────────────────
        elif current == "Selecting_Transaction":
            choice = input("  Enter choice (W/B): ").strip().upper()

            if choice == "W":
                print("  Event: SelectWithdraw")
                current = "Withdrawing"
                print(f"\n[STATE] {current}: {states[current]}\n")

            elif choice == "B":
                print(f"  Event: BalanceInquiry / current balance: ${balance:.2f}")
                # stays in Selecting_Transaction
                print(f"\n[STATE] {current}: {states[current]}\n")

            else:
                print("  Invalid choice. Please enter W or B.")

        # ── WITHDRAWING ───────────────────────────────────────────────────────
        elif current == "Withdrawing":
            try:
                amount = float(input("  Enter withdrawal amount: $"))
            except ValueError:
                print("  Invalid amount. Please enter a number.")
                continue

            # Guard: sufficient funds
            if amount <= 0:
                print("  Guard: [invalid amount] / please enter a positive amount.")

            elif amount > balance:
                print(f"  Guard: [insufficient funds] / balance is ${balance:.2f}")
                print("  Returning to transaction selection...")
                current = "Selecting_Transaction"
                print(f"\n[STATE] {current}: {states[current]}\n")

            else:
                balance -= amount
                print(f"  Action: Dispense ${amount:.2f} / remaining balance: ${balance:.2f}")
                print("  Action: Eject card")

                # Guard: balance is zero → Account Closed
                if balance == 0:
                    print("  Guard: [balance == 0] / close account")
                    current = "Account_Closed"
                    print(f"\n[STATE] {current}: {states[current]}\n")

                else:
                    print("  Transaction complete. Returning to Idle.")
                    current = "Idle"
                    print(f"\n[STATE] {current}: {states[current]}\n")

        # ── REJECTED ──────────────────────────────────────────────────────────
        elif current == "Rejected":
            print("  Action: Eject card / session terminated.")
            current = "Account_Closed"
            print(f"\n[STATE] {current}: {states[current]}\n")

    # ── Session ended ──────────────────────────────────────────────────────────
    print("=" * 50)
    print("  ATM session ended.")
    print("=" * 50)


if __name__ == "__main__":
    atm_run()