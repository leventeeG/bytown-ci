SEED = 26


def uptime_percent(up, total):
    if total <= 0:
        return 0.0
    return round(100 * up / total, 1)


def mgmt_port(index):
    return 9000 + SEED * 10 + index
