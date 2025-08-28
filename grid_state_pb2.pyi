from google.protobuf.internal import containers as _containers
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from typing import ClassVar as _ClassVar, Iterable as _Iterable, Mapping as _Mapping, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class InfoRequest(_message.Message):
    __slots__ = ("client_name",)
    CLIENT_NAME_FIELD_NUMBER: _ClassVar[int]
    client_name: str
    def __init__(self, client_name: _Optional[str] = ...) -> None: ...

class InfoReply(_message.Message):
    __slots__ = ("info_message",)
    INFO_MESSAGE_FIELD_NUMBER: _ClassVar[int]
    info_message: str
    def __init__(self, info_message: _Optional[str] = ...) -> None: ...

class InitRequest(_message.Message):
    __slots__ = ("client_name", "game_name")
    CLIENT_NAME_FIELD_NUMBER: _ClassVar[int]
    GAME_NAME_FIELD_NUMBER: _ClassVar[int]
    client_name: str
    game_name: str
    def __init__(self, client_name: _Optional[str] = ..., game_name: _Optional[str] = ...) -> None: ...

class InitReply(_message.Message):
    __slots__ = ("game_name", "game_state")
    GAME_NAME_FIELD_NUMBER: _ClassVar[int]
    GAME_STATE_FIELD_NUMBER: _ClassVar[int]
    game_name: str
    game_state: _containers.RepeatedScalarFieldContainer[int]
    def __init__(self, game_name: _Optional[str] = ..., game_state: _Optional[_Iterable[int]] = ...) -> None: ...

class Move(_message.Message):
    __slots__ = ("x_coord", "y_coord", "in_game")
    X_COORD_FIELD_NUMBER: _ClassVar[int]
    Y_COORD_FIELD_NUMBER: _ClassVar[int]
    IN_GAME_FIELD_NUMBER: _ClassVar[int]
    x_coord: int
    y_coord: int
    in_game: str
    def __init__(self, x_coord: _Optional[int] = ..., y_coord: _Optional[int] = ..., in_game: _Optional[str] = ...) -> None: ...

class MoveReply(_message.Message):
    __slots__ = ("move", "in_game", "game_state")
    MOVE_FIELD_NUMBER: _ClassVar[int]
    IN_GAME_FIELD_NUMBER: _ClassVar[int]
    GAME_STATE_FIELD_NUMBER: _ClassVar[int]
    move: Move
    in_game: str
    game_state: _containers.RepeatedScalarFieldContainer[int]
    def __init__(self, move: _Optional[_Union[Move, _Mapping]] = ..., in_game: _Optional[str] = ..., game_state: _Optional[_Iterable[int]] = ...) -> None: ...
