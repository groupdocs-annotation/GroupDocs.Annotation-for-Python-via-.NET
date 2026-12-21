from groupdocs.annotation import Metered

PLACEHOLDER = "*****"


def set_metered_license():
    # The public and private keys issued with your metered license
    public_key = PLACEHOLDER
    private_key = PLACEHOLDER
    if PLACEHOLDER in (public_key, private_key):
        print("Set public_key and private_key to your metered keys first.")
        return

    Metered().set_metered_key(public_key, private_key)

    # What has been used so far
    print(f"MB processed: {Metered.get_consumption_quantity()}")
    print(f"Credits used: {Metered.get_consumption_credit()}")


if __name__ == "__main__":
    set_metered_license()