# مكتبة popdf للغة APL

مكتبة popdf للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `popdf`.

## التثبيت

```
عمار مكتبة تحميل popdf
```

أو من داخل مشروعك:

```apl
استورد popdf
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `popdf`، فلازم تكون متسطبة:

```
pip install popdf
```

## الكلمات اللي بتضيفها

**44 عنصراً عربياً** (الدوال: 44، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `بوبدف_ابي_بدف_أضف_نص_واتيرمارك` | `popdf.api.pdf.add_text_watermark` | دالة |
| `بوبدف_ابي_بدف_أضف_واتيرمارك` | `popdf.api.pdf.add_watermark` | دالة |
| `بوبدف_ابي_بدف_أضف_واتيرمارك_حسب_باراميتيرس` | `popdf.api.pdf.add_watermark_by_parameters` | دالة |
| `بوبدف_ابي_بدف_أضف_يمج_واتير` | `popdf.api.pdf.add_img_water` | دالة |
| `بوبدف_ابي_بدف_بدف_2_دوكس` | `popdf.api.pdf.pdf2docx` | دالة |
| `بوبدف_ابي_بدف_بدف_2_يمجس` | `popdf.api.pdf.pdf2imgs` | دالة |
| `بوبدف_ابي_بدف_تكست_2_بدف` | `popdf.api.pdf.txt2pdf` | دالة |
| `بوبدف_ابي_بدف_ديكريبت_4_بدف` | `popdf.api.pdf.decrypt4pdf` | دالة |
| `بوبدف_ابي_بدف_ديل_4_بدف` | `popdf.api.pdf.del4pdf` | دالة |
| `بوبدف_ابي_بدف_قسّم_4_بدف` | `popdf.api.pdf.split4pdf` | دالة |
| `بوبدف_ابي_بدف_ميرج_2_بدف` | `popdf.api.pdf.merge2pdf` | دالة |
| `بوبدف_ابي_بدف_ينكريبت_4_بدف` | `popdf.api.pdf.encrypt4pdf` | دالة |
| `بوبدف_كور_PDF_نوع_مين_PDF` | `popdf.core.PDFType.MainPDF` | دالة |
| `بوبدف_كور_PDF_نوع_مين_PDF_أضف_واتيرمارك` | `popdf.core.PDFType.MainPDF.add_watermark` | دالة |
| `بوبدف_كور_PDF_نوع_مين_PDF_أضف_يمج_واتيرمارك` | `popdf.core.PDFType.MainPDF.add_img_watermark` | دالة |
| `بوبدف_كور_PDF_نوع_مين_PDF_بدف_2_دوكس` | `popdf.core.PDFType.MainPDF.pdf2docx` | دالة |
| `بوبدف_كور_PDF_نوع_مين_PDF_بدف_2_يمجس` | `popdf.core.PDFType.MainPDF.pdf2imgs` | دالة |
| `بوبدف_كور_PDF_نوع_مين_PDF_تكست_2_بدف` | `popdf.core.PDFType.MainPDF.txt2pdf` | دالة |
| `بوبدف_كور_PDF_نوع_مين_PDF_ديكريبت_4_بدف` | `popdf.core.PDFType.MainPDF.decrypt4pdf` | دالة |
| `بوبدف_كور_PDF_نوع_مين_PDF_ديل_4_بدف` | `popdf.core.PDFType.MainPDF.del4pdf` | دالة |
| `بوبدف_كور_PDF_نوع_مين_PDF_قسّم_4_بدف` | `popdf.core.PDFType.MainPDF.split4pdf` | دالة |
| `بوبدف_كور_PDF_نوع_مين_PDF_ملف_2_بدف` | `popdf.core.PDFType.MainPDF.file2pdf` | دالة |
| `بوبدف_كور_PDF_نوع_مين_PDF_ميرج_2_بدف` | `popdf.core.PDFType.MainPDF.merge2pdf` | دالة |
| `بوبدف_كور_PDF_نوع_مين_PDF_ينكريبت_4_بدف` | `popdf.core.PDFType.MainPDF.encrypt4pdf` | دالة |
| `بوبدف_كور_باتش_PDF_نوع_باتش_PDF_نوع` | `popdf.core.Batch_PDFType.Batch_PDFType` | دالة |
| `بوبدف_كور_باتش_PDF_نوع_باتش_PDF_نوع_بدف_2_دوكس` | `popdf.core.Batch_PDFType.Batch_PDFType.pdf2docx` | دالة |
| `بوبدف_كور_باتش_PDF_نوع_باتش_PDF_نوع_بدف_2_ديكريبت_باتش` | `popdf.core.Batch_PDFType.Batch_PDFType.pdf2decryptBatch` | دالة |
| `بوبدف_كور_باتش_PDF_نوع_باتش_PDF_نوع_بدف_2_يمجس` | `popdf.core.Batch_PDFType.Batch_PDFType.pdf2imgs` | دالة |
| `بوبدف_كور_باتش_PDF_نوع_باتش_PDF_نوع_تكست_2_بدف` | `popdf.core.Batch_PDFType.Batch_PDFType.txt2pdf` | دالة |
| `بوبدف_كور_باتش_PDF_نوع_باتش_PDF_نوع_ديل_4_بدف` | `popdf.core.Batch_PDFType.Batch_PDFType.del4pdf` | دالة |
| `بوبدف_كور_باتش_PDF_نوع_باتش_PDF_نوع_قسّم_4_بدفس` | `popdf.core.Batch_PDFType.Batch_PDFType.split4pdfs` | دالة |
| `بوبدف_ليب_بدف_2_دوكس_وتيلس_ثيرد_كونفيرت` | `popdf.lib.pdf2docx_utils.third_convert` | دالة |
| `بوبدف_ليب_بدف_2_يمجس_وتيلس_بدف_إلى_ميرج_يماج` | `popdf.lib.pdf2imgs_utils.pdf_to_merge_image` | دالة |
| `بوبدف_ليب_بدف_2_يمجس_وتيلس_بدف_إلى_يماجيس` | `popdf.lib.pdf2imgs_utils.pdf_to_images` | دالة |
| `بوبدف_ليب_بدف_يكسيبتيونس_PDF_استثناء` | `popdf.lib.pdf_exceptions.PDFException` | دالة |
| `بوبدف_ليب_بدف_يكسيبتيونس_PDF_استثناء_جلب_كود` | `popdf.lib.pdf_exceptions.PDFException.get_code` | دالة |
| `بوبدف_ليب_بدف_يكسيبتيونس_PDF_استثناء_جلب_ميساج` | `popdf.lib.pdf_exceptions.PDFException.get_message` | دالة |
| `بوبدف_ليب_بدفديكريبت_وتيلس_بدف_إلى_ديكريبت` | `popdf.lib.pdfdecrypt_utils.pdf_to_decrypt` | دالة |
| `بوبدف_ليب_ديكريبت_4_بدف_وتيلس_ينكريبت_باتش_بدف` | `popdf.lib.decrypt4pdf_utils.encrypt_batch_pdf` | دالة |
| `بوبدف_ليب_ديكريبت_4_بدف_وتيلس_ينكريبت_سينجل_بدف` | `popdf.lib.decrypt4pdf_utils.encrypt_single_pdf` | دالة |
| `بوبدف_ليب_ديل_4_بدف_وتيلس_ديل_باج` | `popdf.lib.del4pdf_utils.del_page` | دالة |
| `بوبدف_ليب_قسّم_4_بدف_وتيلس_قسّم_فور_بدف` | `popdf.lib.split4pdf_utils.split_for_pdf` | دالة |
| `بوبدف_ليب_ينكريبت_4_بدف_وتيلس_ينكريبت_باتش_بدف` | `popdf.lib.encrypt4pdf_utils.encrypt_batch_pdf` | دالة |
| `بوبدف_ليب_ينكريبت_4_بدف_وتيلس_ينكريبت_سينجل_بدف` | `popdf.lib.encrypt4pdf_utils.encrypt_single_pdf` | دالة |
