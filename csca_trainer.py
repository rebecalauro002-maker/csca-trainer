# CSCA trainer: Maths and Physics, official 2025 syllabus modules
# Run: python csca_trainer.py (Python 3.8+)
# AI features (optional): pip install anthropic, then set the ANTHROPIC_API_KEY environment variable
# While answering: a/b/c/d to answer, q to quit


import json                      # reads and writes the save file
import random                    # shuffles and picks questions
import time                      # exam timer
from pathlib import Path         # file paths

# The save file sits in the same folder as this script
SAVE_FILE = Path(__file__).with_name("csca_progress.json")
AI_FILE = Path(__file__).with_name("csca_ai_questions.json")
AI_MODEL = "claude-haiku-5-5"
SECONDS_PER_QUESTION = 75        # 60 minutes / 48 questions

# Glossary
GLOSSARY = {
    "Domain": "All the x values a function accepts.",
    "Range": "All the y values a function can produce.",
    "Monotonic": "Only goes up, or only goes down, on an interval.",
    "Parity": "Even: f(-x) = f(x). Odd: f(-x) = -f(x).",
    "Derivative": "The rate of change; the slope of the tangent line at a point.",
    "Arithmetic sequence": "You ADD the same number d each step: a_n = a1 + (n-1)d.",
    "Geometric sequence": "You MULTIPLY by the same number r each step: a_n = a1 * r^(n-1).",
    "Eccentricity": "e = c/a. Says how stretched a conic is (ellipse e<1, parabola e=1, hyperbola e>1).",
    "Dot product": "a.b = x1*x2 + y1*y2. Equals 0 when the vectors are perpendicular.",
    "Modulus": "The length of a complex number: |a+bi| = sqrt(a^2+b^2).",
    "Variance": "Average of the squared distances from the mean. Measures spread.",
    "Normal distribution": "Bell-shaped curve, symmetric around the mean (mu).",
    "Momentum": "p = m*v. Total momentum is conserved if there is no external force.",
    "Impulse": "Force times time (F*t). Equals the change in momentum.",
    "Simple harmonic motion": "Back-and-forth motion where the restoring force is proportional to displacement.",
    "Electric potential": "Energy per unit charge at a point, measured in volts.",
    "Lorentz force": "Force on a moving charge in a magnetic field: F = qvB (when v is perpendicular to B).",
    "Ampere force": "Force on a current-carrying wire in a magnetic field: F = BIL.",
    "Lenz's law": "An induced current opposes the change that created it.",
    "Internal energy": "Total microscopic energy of a gas. First law: change in U = Q (heat in) - W (work by gas).",
    "Diffraction": "Waves bending around edges or spreading through narrow gaps.",
    "Interference": "Waves adding up (bright) or cancelling (dark).",
    "Photoelectric effect": "Light knocks electrons out of a metal: Ek_max = h*f - W.",
    "Work function": "The minimum energy (W) needed to free an electron from a metal.",
    "Half-life": "Time for half of the radioactive nuclei to decay.",
}

# Question bank
BANK = {
"Maths: Sets and inequalities": [
 ("A = {1,2,3,4}, B = {3,4,5}. What is A ∩ B?", ["{3,4}", "{1,2,3,4,5}", "{1,2}", "{5}"], "∩ (intersection) keeps only elements found in BOTH sets."),
 ("How many subsets does {a,b,c} have?", ["8", "6", "3", "7"], "A set with n elements has 2^n subsets, including the empty set."),
 ("Solve x² - 5x + 6 < 0.", ["2 < x < 3", "x < 2 or x > 3", "-3 < x < -2", "x > 3"], "(x-2)(x-3) < 0 is negative BETWEEN the roots."),
 ("Solve (x-1)/(x+2) ≤ 0.", ["-2 < x ≤ 1", "-2 ≤ x ≤ 1", "x < -2 or x ≥ 1", "1 ≤ x < 2"], "Negative between -2 and 1. x = -2 is excluded (division by zero)."),
 ("For x > 0, the minimum of x + 4/x is:", ["4", "2", "5", "8"], "AM-GM inequality: x + 4/x ≥ 2·√4 = 4, equal when x = 2."),
 ("Solve |2x - 1| < 5.", ["-2 < x < 3", "x < 3", "-3 < x < 2", "x < -2 or x > 3"], "|u| < 5 means -5 < u < 5."),
 ("U = {1,2,3,4,5}, A = {2,4}. The complement of A is:", ["{1,3,5}", "{2,4}", "{1,2,3,4,5}", "{}"], "Complement: everything in U that is NOT in A."),
 ("If a > b and c < 0, then:", ["ac < bc", "ac > bc", "a + c < b + c", "ac = bc"], "Multiplying by a negative number flips the inequality sign."),
],
"Maths: Functions, sequences, derivatives": [
 ("Domain of f(x) = ln(x - 2)?", ["x > 2", "x ≥ 2", "x > 0", "all real x"], "A logarithm needs a strictly positive input."),
 ("Which function is odd?", ["y = x³", "y = x²", "y = cos x", "y = x + 1"], "Odd means f(-x) = -f(x)."),
 ("log₂ 32 = ?", ["5", "4", "16", "6"], "2^5 = 32."),
 ("Smallest positive period of y = sin 2x?", ["π", "2π", "π/2", "4π"], "Period of sin(kx) is 2π/k."),
 ("Arithmetic sequence: a1 = 2, d = 3. a10 = ?", ["29", "32", "26", "30"], "a_n = a1 + (n-1)d = 2 + 9·3."),
 ("Geometric sequence: a1 = 3, r = 2. Sum of first 5 terms?", ["93", "48", "96", "63"], "S = a1(r^n - 1)/(r - 1) = 3·31."),
 ("Slope of the tangent to y = x² at x = 3?", ["6", "9", "3", "2"], "y' = 2x, so the slope is 6."),
 ("f(x) = x³ - 3x has a local minimum at:", ["x = 1", "x = -1", "x = 0", "x = 3"], "f'(x) = 3x² - 3 = 0 gives ±1; f' changes from - to + at x = 1."),
],
"Maths: Geometry and algebra": [
 ("Slope of the line 2x + 4y - 8 = 0?", ["-1/2", "1/2", "-2", "2"], "y = -x/2 + 2."),
 ("Centre and radius of (x-1)² + (y+2)² = 9?", ["(1,-2), 3", "(-1,2), 3", "(1,-2), 9", "(1,2), 3"], "Form (x-h)² + (y-k)² = r²."),
 ("Eccentricity of x²/25 + y²/9 = 1?", ["4/5", "3/5", "5/4", "9/25"], "c² = a² - b² = 16, so e = 4/5."),
 ("Asymptotes of x²/9 - y²/16 = 1?", ["y = ±(4/3)x", "y = ±(3/4)x", "y = ±(16/9)x", "y = ±(5/3)x"], "Asymptotes: y = ±(b/a)x."),
 ("Focus of the parabola y² = 8x?", ["(2,0)", "(8,0)", "(0,2)", "(4,0)"], "y² = 2px with p = 4; focus is (p/2, 0)."),
 ("a = (2,3), b = (6,k) are perpendicular. k = ?", ["-4", "4", "9", "-9"], "Dot product 12 + 3k = 0."),
 ("Modulus of 3 - 4i?", ["5", "7", "1", "25"], "√(9 + 16)."),
 ("Distance from (0,0,0) to (1,2,2)?", ["3", "5", "9", "√5"], "√(1 + 4 + 4)."),
],
"Maths: Probability and statistics": [
 ("Two fair coins. P(exactly one head)?", ["1/2", "1/4", "3/4", "1/3"], "HT and TH out of 4 outcomes."),
 ("Two dice. P(sum = 7)?", ["1/6", "7/36", "1/12", "5/36"], "6 favourable outcomes out of 36."),
 ("Bag: 3 red, 2 blue. Draw 2 without replacement. P(both red)?", ["3/10", "9/25", "3/5", "2/5"], "(3/5)·(2/4)."),
 ("Mean of 2, 4, 6, 8, 10?", ["6", "5", "7", "8"], "30 / 5."),
 ("Variance of 1, 2, 3?", ["2/3", "1", "2", "√2"], "Mean 2; squared distances 1, 0, 1; average 2/3."),
 ("X ~ N(5, σ²). P(X > 5) = ?", ["0.5", "0.68", "0.95", "0"], "The normal curve is symmetric around its mean."),
 ("Ways to choose 2 students from 6?", ["15", "30", "12", "36"], "C(6,2) = 6·5/2."),
 ("Each value in a data set is increased by 10. The variance:", ["does not change", "increases by 10", "increases by 100", "doubles"], "Shifting data does not change its spread."),
],
"Physics: Mechanics": [
 ("A body starts at rest with a = 2 m/s². Distance in 5 s?", ["25 m", "10 m", "50 m", "20 m"], "s = ½at²."),
 ("Net force 10 N on a 2 kg mass. Acceleration?", ["5 m/s²", "20 m/s²", "0.2 m/s²", "8 m/s²"], "F = ma."),
 ("2 kg at 3 m/s sticks to 1 kg at rest. Final speed?", ["2 m/s", "3 m/s", "1.5 m/s", "1 m/s"], "Momentum: 6 = 3·v."),
 ("Free fall from 20 m (g = 10). Speed at the ground?", ["20 m/s", "10 m/s", "200 m/s", "40 m/s"], "v² = 2gh = 400."),
 ("Uniform circular motion: the acceleration points:", ["to the centre", "along the velocity", "outwards", "nowhere, it is zero"], "Centripetal acceleration = v²/r."),
 ("Distance between two masses doubles. Gravity becomes:", ["1/4", "1/2", "2 times", "4 times"], "Inverse-square law: F ∝ 1/r²."),
 ("A wave has f = 50 Hz and λ = 4 m. Speed?", ["200 m/s", "12.5 m/s", "54 m/s", "0.08 m/s"], "v = fλ."),
 ("In simple harmonic motion, speed is greatest at:", ["the equilibrium position", "maximum displacement", "halfway", "every point equally"], "At the centre all energy is kinetic."),
],
"Physics: Electromagnetism": [
 ("Distance between two charges halves. Coulomb force becomes:", ["4 times", "2 times", "1/2", "1/4"], "F = kq1q2/r²."),
 ("R1 = 3 Ω and R2 = 6 Ω in parallel. Total?", ["2 Ω", "9 Ω", "4.5 Ω", "18 Ω"], "R = R1R2/(R1+R2)."),
 ("12 V across 4 Ω. Power?", ["36 W", "48 W", "3 W", "16 W"], "P = U²/R."),
 ("Electric field lines point:", ["from high to low potential", "from low to high potential", "along equipotential lines", "from negative to positive charge"], "The field points the way potential decreases."),
 ("B = 2 T, I = 3 A, L = 0.5 m, wire ⟂ field. Force?", ["3 N", "1.5 N", "12 N", "0 N"], "Ampere force F = BIL."),
 ("A charge moves parallel to a magnetic field. The force is:", ["zero", "qvB", "qE", "qvB/2"], "F = qvB·sinθ and θ = 0."),
 ("Flux changes by 6 Wb in 2 s through 10 turns. Average emf?", ["30 V", "3 V", "12 V", "120 V"], "Faraday: emf = nΔΦ/Δt."),
 ("Lenz's law says the induced current:", ["opposes the change in flux", "increases the change in flux", "is always clockwise", "needs no closed circuit"], "It follows from conservation of energy."),
],
"Physics: Thermodynamics": [
 ("Ideal gas, constant T: volume halves. Pressure:", ["doubles", "halves", "stays", "quadruples"], "Boyle: pV = constant."),
 ("Constant volume: T goes 300 K to 600 K. Pressure:", ["doubles", "halves", "stays", "rises by 300 Pa"], "p/T = constant (T in kelvin)."),
 ("A gas absorbs 500 J and does 200 J of work. ΔU = ?", ["+300 J", "+700 J", "-300 J", "+200 J"], "ΔU = Q - W."),
 ("Average kinetic energy of gas molecules depends on:", ["temperature only", "pressure only", "volume only", "molecular mass"], "Ek = (3/2)kT."),
 ("27 °C in kelvin is about:", ["300 K", "27 K", "246 K", "327 K"], "T = t + 273."),
 ("In an adiabatic compression of an ideal gas:", ["temperature rises", "temperature falls", "heat flows in", "temperature is constant"], "Q = 0 and work done on the gas raises U."),
 ("Brownian motion is evidence of:", ["random motion of molecules", "gravity", "electric forces only", "molecules at rest"], "Visible particles are hit unevenly by moving molecules."),
 ("Isothermal expansion of an ideal gas:", ["Q = W", "Q = 0", "W = 0", "ΔU > 0"], "T constant means ΔU = 0."),
],
"Physics: Optics": [
 ("Angle of incidence 30°. Angle of reflection?", ["30°", "60°", "90°", "15°"], "Angles are measured from the normal and are equal."),
 ("Light in a medium with n = 1.5 has speed:", ["2×10⁸ m/s", "3×10⁸ m/s", "4.5×10⁸ m/s", "1.5×10⁸ m/s"], "v = c/n."),
 ("Total internal reflection needs light going:", ["from dense to less dense, above the critical angle", "from less dense to dense", "along the normal", "from dense to less dense, below the critical angle"], "Both conditions are required."),
 ("sin i = 0.75 entering from air, n = 1.5. sin r = ?", ["0.5", "1.125", "0.75", "0.25"], "Snell: sin i = n·sin r."),
 ("Double slit: longer wavelength makes fringes:", ["wider apart", "closer", "unchanged", "disappear"], "Fringe spacing Δx = λL/d."),
 ("Diffraction is most obvious when the gap is:", ["about the wavelength or smaller", "much larger than the wavelength", "made of glass", "circular only"], "Small gaps spread waves more."),
 ("Which shows light is a transverse wave?", ["polarization", "reflection", "refraction", "interference"], "Only transverse waves can be polarized."),
 ("Critical angle C for n = 2 into air?", ["30°", "45°", "60°", "90°"], "sin C = 1/n = 0.5."),
],
"Physics: Modern physics": [
 ("Photoelectrons' maximum kinetic energy depends on:", ["light frequency", "light intensity", "exposure time", "metal area"], "Ek = hf - W."),
 ("Below the threshold frequency, brighter light:", ["emits no electrons", "emits more electrons", "emits faster electrons", "emits after a delay"], "Each photon has too little energy."),
 ("An alpha particle is:", ["a helium-4 nucleus", "an electron", "a photon", "a neutron"], "2 protons and 2 neutrons."),
 ("After beta-minus decay, the atomic number:", ["increases by 1", "decreases by 1", "decreases by 2", "is unchanged"], "A neutron becomes a proton plus an electron."),
 ("Half-life 2 days. Fraction left after 6 days?", ["1/8", "1/3", "1/6", "1/4"], "Three half-lives: (1/2)³."),
 ("Rutherford's scattering experiment showed:", ["a small, dense nucleus", "electrons have waves", "neutrons exist", "energy levels"], "Few alpha particles bounced back strongly."),
 ("An electron drops to a lower energy level. It:", ["emits a photon", "absorbs a photon", "emits a neutron", "changes nothing"], "Photon energy hf = E_high - E_low."),
 ("Mass-energy relation:", ["E = mc²", "E = mgh", "E = ½mv²", "E = hf/c"], "A small mass defect releases a lot of energy."),
],
}

# Saving and loading
# Loads saved progress, or starts empty
def load_progress():
    try:
        return json.loads(SAVE_FILE.read_text(encoding="utf-8"))
    except (FileNotFoundError, json.JSONDecodeError):
        return {}


# Saves progress to the file
def save_progress(progress):
    SAVE_FILE.write_text(json.dumps(progress, indent=2, ensure_ascii=False), encoding="utf-8")


# Saves one answer: times seen, times right, current streak
def record(progress, question, correct):
    stats = progress.setdefault(question, {"seen": 0, "right": 0, "streak": 0})
    stats["seen"] += 1
    stats["right"] += int(correct)                       # True = 1, False = 0
    stats["streak"] = stats["streak"] + 1 if correct else 0
    save_progress(progress)

# Weakness detection
# Total answers and correct answers in a topic
def topic_stats(progress, topic):
    rows = [progress[q] for q, _, _ in BANK[topic] if q in progress]
    return sum(r["seen"] for r in rows), sum(r["right"] for r in rows)


# Higher weight means the question shows up more often
def weight(progress, topic, question):
    seen, right = topic_stats(progress, topic)
    # The +1 and +2 stop one answer from reading as 0% or 100%
    topic_weakness = (seen - right + 1) / (seen + 2)
    stats = progress.get(question)
    if stats is None:
        personal = 2.0                                   # new question
    elif stats["streak"] == 0:
        personal = 3.0                                   # wrong last time
    else:
        personal = 1.0 / (1 + stats["streak"])           # known questions appear less
    return topic_weakness * personal


# Picks questions by weight, without repeats
def smart_pick(progress, pool, amount):
    pool = list(pool)                                    # copy of the list
    chosen = []
    while pool and len(chosen) < amount:
        weights = [weight(progress, t, item[0]) for t, item in pool]
        index = random.choices(range(len(pool)), weights=weights)[0]
        chosen.append(pool.pop(index))
    return chosen


# All questions for Maths, Physics or both
def all_questions(subject=""):
    return [(t, item) for t, items in BANK.items() if t.startswith(subject) for item in items]

# AI features
# Sends a prompt to Claude, returns None if AI is unavailable
def ask_ai(prompt):
    try:
        import anthropic
        reply = anthropic.Anthropic().messages.create(model=AI_MODEL, max_tokens=4000, messages=[{"role": "user", "content": prompt}])
        return "".join(block.text for block in reply.content if block.type == "text")
    except Exception as error:
        print("AI unavailable:", error)
        return None


# Adds saved AI questions to the bank
def load_ai_questions():
    try:
        for topic, items in json.loads(AI_FILE.read_text(encoding="utf-8")).items():
            if topic in BANK:
                BANK[topic].extend(items)
    except (FileNotFoundError, json.JSONDecodeError):
        pass


# Writes new questions on your weakest topic and saves them
def ai_new_questions(progress):
    def accuracy(topic):
        seen, right = topic_stats(progress, topic)
        return (right + 1) / (seen + 2)
    topic = min(BANK, key=accuracy)
    print(f"Writing questions on: {topic}")
    text = ask_ai(f"Write 5 new CSCA exam multiple-choice questions for '{topic}', exam difficulty, plain text maths. "
                  'Reply with only a JSON list of [question, [correct, wrong, wrong, wrong], short explanation]. '
                  "Do not repeat these: " + " | ".join(item[0] for item in BANK[topic]))
    if not text:
        return
    try:
        items = json.loads(text[text.index("["):text.rindex("]") + 1])
        # Keep only well-formed questions
        items = [[q, o, w] for q, o, w in items if len(set(o)) == 4]
    except (ValueError, TypeError):
        print("The AI reply was not usable, try again.")
        return
    try:
        saved = json.loads(AI_FILE.read_text(encoding="utf-8"))
    except (FileNotFoundError, json.JSONDecodeError):
        saved = {}
    saved.setdefault(topic, []).extend(items)
    AI_FILE.write_text(json.dumps(saved, indent=2, ensure_ascii=False), encoding="utf-8")
    BANK[topic].extend(items)
    print("AI questions can contain mistakes, check anything that looks odd.")
    run_quiz(progress, [(topic, item) for item in items])


# Free questions to an AI tutor
def ai_tutor():
    while True:
        question = input("\nAsk the tutor (Enter to go back): ").strip()
        if not question:
            return
        answer = ask_ai("You are a CSCA Maths and Physics tutor. Answer briefly in plain text: " + question)
        if not answer:
            return
        print(answer)


# Asking questions
# Runs a quiz; exam mode is timed and hides feedback
def run_quiz(progress, questions, exam=False):
    if not questions:
        print("\nNothing to practise here yet.")
        return
    deadline = time.time() + SECONDS_PER_QUESTION * len(questions)
    score, answered, mistakes = 0, 0, []

    for number, (topic, (question, options, why)) in enumerate(questions, 1):
        if exam:
            left = int(deadline - time.time())
            if left <= 0:
                print("\nTime is up!")
                break
            print(f"\nTime left: {left // 60}:{left % 60:02d}")    # minutes:seconds
        shuffled = random.sample(options, len(options))           # mix the options
        print(f"\n[{number}/{len(questions)}] {topic}\n{question}")
        for letter, option in zip("abcd", shuffled):              # label options a to d
            print(f"   {letter}) {option}")

        reply = ""
        while reply not in ("a", "b", "c", "d", "q"):             # wait for a valid key
            reply = input("Your answer: ").strip().lower()
        if reply == "q":
            break
        if exam and time.time() > deadline:
            print("\nTime is up! That last answer does not count.")
            break

        correct = shuffled["abcd".index(reply)] == options[0]     # first option is the correct one
        record(progress, question, correct)
        answered += 1
        score += int(correct)
        if not correct:
            mistakes.append((question, options[0], why))
        if not exam:
            print("Correct!" if correct else f"Wrong. Answer: {options[0]}")
            print("Why:", why)
            if not correct and input("Type e for an AI explanation, or Enter: ").strip().lower() == "e":
                print(ask_ai(f"Explain step by step, briefly, in plain text. Question: {question} "
                             f"Correct answer: {options[0]}. I chose: {shuffled['abcd'.index(reply)]}. Why is mine wrong?") or "")

    total = len(questions) if exam else answered                  # unanswered counts as wrong
    if total:
        print(f"\nScore: {score}/{total} = {100 * score / total:.0f} points out of 100")
    if exam:
        for question, answer, why in mistakes:
            print(f"\n- {question}\n  Answer: {answer}. {why}")


def show_stats(progress):
    print("\nTOPIC                                      ACCURACY")
    for topic in BANK:
        seen, right = topic_stats(progress, topic)
        if seen:
            percent = right / seen
            bar = "#" * round(percent * 10)
            print(f"{topic:42} {percent:4.0%}  {bar:10}  ({seen} answers)")
        else:
            print(f"{topic:42}   -   not started")


def choose_topic():
    names = list(BANK)
    for i, name in enumerate(names, 1):
        print(f"  {i}) {name}")
    reply = input("Topic number: ").strip()
    if reply.isdigit() and 1 <= int(reply) <= len(names):
        return names[int(reply) - 1]
    return None

# Main menu
def main():
    load_ai_questions()
    progress = load_progress()
    while True:
        print("""
===== CSCA TRAINER =====
1) Smart practice (targets your weak points), 10 questions
2) Practise one topic
3) Redo my mistakes
4) Mock exam: Maths (timed)
5) Mock exam: Physics (timed)
6) My progress
7) Glossary of difficult terms
8) AI: new questions on my weakest topic
9) AI: ask the tutor
0) Exit""")
        choice = input("Choose: ").strip()
        if choice == "1":
            run_quiz(progress, smart_pick(progress, all_questions(), 10))
        elif choice == "2":
            topic = choose_topic()
            if topic:
                pool = [(topic, item) for item in BANK[topic]]
                run_quiz(progress, smart_pick(progress, pool, len(pool)))
        elif choice == "3":
            # Streak 0 = last answer was wrong
            wrong = [(t, i) for t, i in all_questions() if progress.get(i[0], {}).get("streak") == 0]
            random.shuffle(wrong)
            run_quiz(progress, wrong)
        elif choice in ("4", "5"):
            pool = all_questions("Maths" if choice == "4" else "Physics")
            run_quiz(progress, random.sample(pool, min(48, len(pool))), exam=True)
        elif choice == "6":
            show_stats(progress)
        elif choice == "7":
            for term, meaning in GLOSSARY.items():
                print(f"\n{term}: {meaning}")
        elif choice == "8":
            ai_new_questions(progress)
        elif choice == "9":
            ai_tutor()
        elif choice == "0":
            print("Progress saved. Good luck!")
            break


# Start the menu only when this file is run directly
if __name__ == "__main__":
    main()
