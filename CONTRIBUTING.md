# Katkıda Bulunma

Büyük değişikliklerden önce bir issue açarak önerinizi tartışın. Hata düzeltmeleri ve küçük
iyileştirmeler için doğrudan pull request açabilirsiniz.

## Geliştirme Ortamı

Python 3.11 veya üzeri gerekir:

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install -e ".[dev]"
```

Windows PowerShell'de ortamı `.\\.venv\\Scripts\\Activate.ps1` ile etkinleştirin.

## Testler

Değişiklik göndermeden önce test paketini çalıştırın:

```bash
python -m pytest tests/ -v
```

## Pull Request

Pull request açıklamasında değişikliğin amacını, kullanıcıya etkisini ve çalıştırılan testleri
belirtin. Her pull request'i tek bir konuya odaklı tutmaya özen gösterin.
