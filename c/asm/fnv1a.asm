; ---------------------------------------------------------------------------
; fnv1a.asm - 64 bit FNV-1a implemented in x86-64 NASM (System V ABI).
;
; Exported symbols (C prototypes in c/include/ams_core.h):
;   uint64_t ams_fnv1a64(const void *data, size_t len)
;   uint64_t ams_finding_hash64(const char *severity, const char *rule_id,
;                               const char *subject)
;   void     ams_finding_hash(const char *severity, const char *rule_id,
;                             const char *subject, char out_hex[17])
;
; The routine is used by the C model builder to deduplicate findings: two
; findings with the same (severity, rule, subject) triple always produce the
; same 64 bit value, so the Python driver can de-duplicate a batch scan
; without shipping the full records around.
;
; Build:  nasm -f elf64 -O2 fnv1a.asm -o fnv1a.o
; ---------------------------------------------------------------------------

        default rel
        section .text

%define FNV_OFFSET 0xcbf29ce484222325
%define FNV_PRIME  0x00000100000001b3

; ---------------------------------------------------------------------------
; uint64_t ams_fnv1a64(const void *data, size_t len)
;   rdi = data, rsi = len -> rax = hash
; ---------------------------------------------------------------------------
        global  ams_fnv1a64
ams_fnv1a64.type:
ams_fnv1a64:
        mov     rax, FNV_OFFSET          ; hash = offset basis
        test    rsi, rsi
        jz      .done
        xor     ecx, ecx                 ; index = 0
.loop:
        movzx   edx, byte [rdi + rcx]    ; byte = data[i]
        xor     rax, rdx                 ; hash ^= byte
        mov     r8, FNV_PRIME
        imul    rax, r8                  ; hash *= prime (64 bit low half)
        inc     rcx
        cmp     rcx, rsi
        jb      .loop
.done:
        ret
ams_fnv1a64.size:

; ---------------------------------------------------------------------------
; internal: hash a NUL terminated string starting with seed in rax
;   rsi = string pointer -> rax = hash, rsi advanced past the NUL
; ---------------------------------------------------------------------------
hash_cstr:
        test    rsi, rsi
        jz      .empty
.next:
        movzx   edx, byte [rsi]
        test    dl, dl
        jz      .empty
        xor     rax, rdx
        mov     r8, FNV_PRIME
        imul    rax, r8
        inc     rsi
        jmp     .next
.empty:
        ret

; ---------------------------------------------------------------------------
; uint64_t ams_finding_hash64(const char *severity, const char *rule_id,
;                             const char *subject)
;   The three fields are concatenated with a 0x1f (unit separator) between
;   them before hashing, which matches the Python reference implementation
;   in python/manifest_analyzer/hashutil.py.
; ---------------------------------------------------------------------------
        global  ams_finding_hash64
ams_finding_hash64.type:
ams_finding_hash64:
        push    rbx
        push    r12
        push    r13
        mov     rbx, rsi                 ; rule_id
        mov     r12, rdx                 ; subject
        mov     rax, FNV_OFFSET
        mov     rsi, rdi                 ; severity
        call    hash_cstr
        mov     r13d, 0x1f               ; separator
        mov     rdx, r13
        xor     rax, rdx
        mov     r8, FNV_PRIME
        imul    rax, r8
        mov     rsi, rbx                 ; rule_id
        call    hash_cstr
        mov     rdx, r13
        xor     rax, rdx
        mov     r8, FNV_PRIME
        imul    rax, r8
        mov     rsi, r12                 ; subject
        call    hash_cstr
        pop     r13
        pop     r12
        pop     rbx
        ret
ams_finding_hash64.size:

; ---------------------------------------------------------------------------
; void ams_finding_hash(const char *severity, const char *rule_id,
;                       const char *subject, char out_hex[17])
;   rcx points at a 17 byte buffer which receives the hash as lowercase hex.
; ---------------------------------------------------------------------------
        global  ams_finding_hash
ams_finding_hash.type:
ams_finding_hash:
        push    rbx
        push    r12
        mov     rbx, rcx                 ; out_hex
        call    ams_finding_hash64
        lea     r12, [hexdigits]
        xor     ecx, ecx                 ; i = 0
.hexloop:
        mov     rdx, rax
        shr     rdx, 60                  ; top nibble
        movzx   edx, byte [r12 + rdx]
        mov     [rbx + rcx], dl
        shl     rax, 4                   ; shift in next nibble
        inc     rcx
        cmp     rcx, 16
        jb      .hexloop
        mov     byte [rbx + 16], 0
        pop     r12
        pop     rbx
        ret
ams_finding_hash.size:

        section .rodata
hexdigits:
        db      "0123456789abcdef"

        section .note.GNU-stack noalloc noexec nowrite progbits
