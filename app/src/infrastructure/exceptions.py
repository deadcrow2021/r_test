class InfrastructureError(Exception):
    pass


# class NotFoundError(InfrastructureError):
#     def __init__(self, id: int = None) -> None:
#         if id:
#             msg = f"Не удалось объект с id: {id}"
#         else:
#             msg = "Не удалось найти ни объекта"
#         super().__init__(msg)
