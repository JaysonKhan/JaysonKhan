# Sync

Bu repo Mac va Windows o'rtasida GitHub orqali ikki tomonlama sinxronlanadi.
`sync` skripti o'zgarishlarni commit qiladi, `pull --rebase` qiladi va push qiladi.
Conflict chiqsa, hech narsani buzmasdan to'xtaydi va logga yozadi.

## Mac

```bash
git clone https://github.com/JaysonKhan/JaysonKhan.git ~/Developer/JaysonKhan
bash ~/Developer/JaysonKhan/.sync/install-mac.sh
```

Log: `~/Library/Logs/jaysonkhan-sync.log`

## Windows

1. [Git for Windows](https://git-scm.com/download/win) ni o'rnating (Git Credential Manager bilan birga keladi).
2. PowerShell'da:

```powershell
git clone https://github.com/JaysonKhan/JaysonKhan.git $HOME\JaysonKhan
powershell -ExecutionPolicy Bypass -File $HOME\JaysonKhan\.sync\install-windows.ps1
```

Birinchi push'da brauzer orqali GitHub'ga kirish so'raladi.
Log: `%LOCALAPPDATA%\jaysonkhan-sync.log`

## Qo'lda ishga tushirish

- Mac: `bash .sync/sync.sh`
- Windows: `powershell -File .sync\sync.ps1`

## Conflict bo'lsa

Bitta fayl ikkala kompyuterda bir vaqtda o'zgarsa, sinxron to'xtaydi.
Repo papkasida `git pull --rebase` qiling, conflict'ni hal qiling, keyin `git rebase --continue` va `git push`.
