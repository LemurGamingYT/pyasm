section .data
  message db 'Hello, world!', 0
  message_length equ $ - message

section .text
  global _WinMain@16
  extern _GetStdHandle@4
  extern _WriteConsoleA@20
  extern _ExitProcess@4

_WinMain@16:
  push -11
  call _GetStdHandle@4
  mov eax, ecx
  push 0
  push message_length
  push message
  push ecx
  call _WriteConsoleA@20
  add esp, 16
  push 0
  call _ExitProcess@4
