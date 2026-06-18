from sys import argv

def desc_score(score):
    if score < 0 or score > 100:
        return "Invalid score. Use 0-100."
    if score >= 90:
        return f"Score {score}: A. Keep stretching."
    if score >= 80:
        return f"Score {score}: B. Practice edge cases."
    if score >= 70:
        return f"Score {score}: C. Review weak spots."
    if score >= 60:
        return f"Score {score}: D. Repeat the basics."
    return f"Score {score}: F. Ask for help and retry."


def main():
    score = int(argv[1])
    result = desc_score(score)
    print(result)

if __name__ == "__main__":
    main()