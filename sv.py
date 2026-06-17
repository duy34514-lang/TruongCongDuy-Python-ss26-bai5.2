from abc import ABC, abstractmethod


class Companion(ABC):

    def __init__(self, name, level=1, **kwargs):
        self.name = name
        self.level = level

    @abstractmethod
    def unleash_skill(self):
        pass

    def __add__(self, other):

        if not isinstance(other, Companion):
            raise TypeError(
                "Chỉ có thể lai tạo 2 sinh vật cùng loài!"
            )

        if type(self) != type(other):
            raise TypeError(
                "Chỉ có thể lai tạo 2 sinh vật cùng loài!"
            )

        new_name = self.name + " " + other.name

        if isinstance(self, Pet):

            return Pet(
                new_name,
                bonus_atk=self.bonus_atk + other.bonus_atk,
                level=self.level + 1
            )

        if isinstance(self, Mount):

            return Mount(
                new_name,
                bonus_speed=self.bonus_speed + other.bonus_speed,
                level=self.level + 1
            )

        if isinstance(self, Dragon):

            return Dragon(
                new_name,
                bonus_atk=self.bonus_atk + other.bonus_atk,

                bonus_speed=self.bonus_speed + other.bonus_speed,

                level=self.level + 1
            )


class Pet(Companion):

    def __init__(
        self,
        name,
        bonus_atk,
        level=1,
        **kwargs
    ):

        super().__init__(
            name,
            level,
            **kwargs
        )

        self.bonus_atk = bonus_atk

    def unleash_skill(self):

        print(
            f"{self.name}: "
            f"Tấn công kẻ thù, gây "
            f"{self.bonus_atk} sát thương!"
        )


class Mount(Companion):

    def __init__(
        self,
        name,
        bonus_speed,
        level=1,
        **kwargs
    ):

        super().__init__(
            name,
            level,
            **kwargs
        )

        self.bonus_speed = bonus_speed

    def unleash_skill(self):

        print(
            f"{self.name}: "
            f"Tăng tốc độ di chuyển thêm "
            f"{self.bonus_speed} điểm!"
        )


class Dragon(Pet, Mount):

    def __init__(
        self,
        name,
        bonus_atk,
        bonus_speed,
        level=1,
        **kwargs
    ):

        super().__init__(
            name,
            bonus_atk=bonus_atk,
            bonus_speed=bonus_speed,
            level=level,
            **kwargs
        )

        self.bonus_speed = bonus_speed

    def unleash_skill(self):

        Pet.unleash_skill(self)
        Mount.unleash_skill(self)


if __name__ == "__main__":

    print("=== TEST ABC ===")

    try:

        c = Companion("Test")

    except TypeError as e:

        print(e)

    p1 = Pet(
        "Sói Trắng",
        bonus_atk=50
    )

    p2 = Pet(
        "Sói Đen",
        bonus_atk=60
    )

    p3 = p1 + p2

    print("\n=== Lai tạo ===")

    print(
        p3.name,
        p3.level,
        p3.bonus_atk
    )

    print("\n=== Trap Operator ===")

    m1 = Mount(
        "Hắc Mã",
        bonus_speed=20
    )

    try:

        x = p1 + m1

    except TypeError as e:

        print(e)

    try:

        x = p1 + 100

    except TypeError as e:

        print(e)
    print("\n=== Dragon ===")

    d1 = Dragon(
        "Rồng Lửa",
        bonus_atk=500,
        bonus_speed=200
    )

    print(
        d1.name,
        d1.bonus_atk,
        d1.bonus_speed
    )

    print("\n=== Xuất chiến ===")
    equipped = [
        p3,
        m1,
        d1
    ]

    for companion in equipped:
        companion.unleash_skill()
