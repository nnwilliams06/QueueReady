# QueueReady - Staffing Needs
# Defines the number of employees needed for each skill.

staffing_needs = {
    "Networking": 3,
    "Information Assurance": 2,
    "Customer Service": 4,
    "Cybersecurity": 2,
    "Data Analysis": 2
}


def get_staffing_needs():
    """Return the required employee count for each skill."""
    return staffing_needs.copy()
