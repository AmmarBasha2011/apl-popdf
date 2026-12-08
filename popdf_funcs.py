"""مولّد تلقائياً — مكتبة popdf لـ APL.

مكتبة popdf للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية popdf، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

POPDF_FUNCS = {
    "بوبدف_ابي_بدف_أضف_نص_واتيرمارك": "popdf.api.pdf.add_text_watermark",
    "بوبدف_ابي_بدف_أضف_واتيرمارك": "popdf.api.pdf.add_watermark",
    "بوبدف_ابي_بدف_أضف_واتيرمارك_حسب_باراميتيرس": "popdf.api.pdf.add_watermark_by_parameters",
    "بوبدف_ابي_بدف_أضف_يمج_واتير": "popdf.api.pdf.add_img_water",
    "بوبدف_ابي_بدف_بدف_2_دوكس": "popdf.api.pdf.pdf2docx",
    "بوبدف_ابي_بدف_بدف_2_يمجس": "popdf.api.pdf.pdf2imgs",
    "بوبدف_ابي_بدف_تكست_2_بدف": "popdf.api.pdf.txt2pdf",
    "بوبدف_ابي_بدف_ديكريبت_4_بدف": "popdf.api.pdf.decrypt4pdf",
    "بوبدف_ابي_بدف_ديل_4_بدف": "popdf.api.pdf.del4pdf",
    "بوبدف_ابي_بدف_قسّم_4_بدف": "popdf.api.pdf.split4pdf",
    "بوبدف_ابي_بدف_ميرج_2_بدف": "popdf.api.pdf.merge2pdf",
    "بوبدف_ابي_بدف_ينكريبت_4_بدف": "popdf.api.pdf.encrypt4pdf",
    "بوبدف_كور_PDF_نوع_مين_PDF": "popdf.core.PDFType.MainPDF",
    "بوبدف_كور_PDF_نوع_مين_PDF_أضف_واتيرمارك": "popdf.core.PDFType.MainPDF.add_watermark",
    "بوبدف_كور_PDF_نوع_مين_PDF_أضف_يمج_واتيرمارك": "popdf.core.PDFType.MainPDF.add_img_watermark",
    "بوبدف_كور_PDF_نوع_مين_PDF_بدف_2_دوكس": "popdf.core.PDFType.MainPDF.pdf2docx",
    "بوبدف_كور_PDF_نوع_مين_PDF_بدف_2_يمجس": "popdf.core.PDFType.MainPDF.pdf2imgs",
    "بوبدف_كور_PDF_نوع_مين_PDF_تكست_2_بدف": "popdf.core.PDFType.MainPDF.txt2pdf",
    "بوبدف_كور_PDF_نوع_مين_PDF_ديكريبت_4_بدف": "popdf.core.PDFType.MainPDF.decrypt4pdf",
    "بوبدف_كور_PDF_نوع_مين_PDF_ديل_4_بدف": "popdf.core.PDFType.MainPDF.del4pdf",
    "بوبدف_كور_PDF_نوع_مين_PDF_قسّم_4_بدف": "popdf.core.PDFType.MainPDF.split4pdf",
    "بوبدف_كور_PDF_نوع_مين_PDF_ملف_2_بدف": "popdf.core.PDFType.MainPDF.file2pdf",
    "بوبدف_كور_PDF_نوع_مين_PDF_ميرج_2_بدف": "popdf.core.PDFType.MainPDF.merge2pdf",
    "بوبدف_كور_PDF_نوع_مين_PDF_ينكريبت_4_بدف": "popdf.core.PDFType.MainPDF.encrypt4pdf",
    "بوبدف_كور_باتش_PDF_نوع_باتش_PDF_نوع": "popdf.core.Batch_PDFType.Batch_PDFType",
    "بوبدف_كور_باتش_PDF_نوع_باتش_PDF_نوع_بدف_2_دوكس": "popdf.core.Batch_PDFType.Batch_PDFType.pdf2docx",
    "بوبدف_كور_باتش_PDF_نوع_باتش_PDF_نوع_بدف_2_ديكريبت_باتش": "popdf.core.Batch_PDFType.Batch_PDFType.pdf2decryptBatch",
    "بوبدف_كور_باتش_PDF_نوع_باتش_PDF_نوع_بدف_2_يمجس": "popdf.core.Batch_PDFType.Batch_PDFType.pdf2imgs",
    "بوبدف_كور_باتش_PDF_نوع_باتش_PDF_نوع_تكست_2_بدف": "popdf.core.Batch_PDFType.Batch_PDFType.txt2pdf",
    "بوبدف_كور_باتش_PDF_نوع_باتش_PDF_نوع_ديل_4_بدف": "popdf.core.Batch_PDFType.Batch_PDFType.del4pdf",
    "بوبدف_كور_باتش_PDF_نوع_باتش_PDF_نوع_قسّم_4_بدفس": "popdf.core.Batch_PDFType.Batch_PDFType.split4pdfs",
    "بوبدف_ليب_بدف_2_دوكس_وتيلس_ثيرد_كونفيرت": "popdf.lib.pdf2docx_utils.third_convert",
    "بوبدف_ليب_بدف_2_يمجس_وتيلس_بدف_إلى_ميرج_يماج": "popdf.lib.pdf2imgs_utils.pdf_to_merge_image",
    "بوبدف_ليب_بدف_2_يمجس_وتيلس_بدف_إلى_يماجيس": "popdf.lib.pdf2imgs_utils.pdf_to_images",
    "بوبدف_ليب_بدف_يكسيبتيونس_PDF_استثناء": "popdf.lib.pdf_exceptions.PDFException",
    "بوبدف_ليب_بدف_يكسيبتيونس_PDF_استثناء_جلب_كود": "popdf.lib.pdf_exceptions.PDFException.get_code",
    "بوبدف_ليب_بدف_يكسيبتيونس_PDF_استثناء_جلب_ميساج": "popdf.lib.pdf_exceptions.PDFException.get_message",
    "بوبدف_ليب_بدفديكريبت_وتيلس_بدف_إلى_ديكريبت": "popdf.lib.pdfdecrypt_utils.pdf_to_decrypt",
    "بوبدف_ليب_ديكريبت_4_بدف_وتيلس_ينكريبت_باتش_بدف": "popdf.lib.decrypt4pdf_utils.encrypt_batch_pdf",
    "بوبدف_ليب_ديكريبت_4_بدف_وتيلس_ينكريبت_سينجل_بدف": "popdf.lib.decrypt4pdf_utils.encrypt_single_pdf",
    "بوبدف_ليب_ديل_4_بدف_وتيلس_ديل_باج": "popdf.lib.del4pdf_utils.del_page",
    "بوبدف_ليب_قسّم_4_بدف_وتيلس_قسّم_فور_بدف": "popdf.lib.split4pdf_utils.split_for_pdf",
    "بوبدف_ليب_ينكريبت_4_بدف_وتيلس_ينكريبت_باتش_بدف": "popdf.lib.encrypt4pdf_utils.encrypt_batch_pdf",
    "بوبدف_ليب_ينكريبت_4_بدف_وتيلس_ينكريبت_سينجل_بدف": "popdf.lib.encrypt4pdf_utils.encrypt_single_pdf",
}

POPDF_CONSTS = {
}

IMPORT_MODULES = ['popdf', 'popdf.api.pdf', 'popdf.core.Batch_PDFType', 'popdf.core.PDFType', 'popdf.lib.decrypt4pdf_utils', 'popdf.lib.del4pdf_utils', 'popdf.lib.encrypt4pdf_utils', 'popdf.lib.pdf2docx_utils', 'popdf.lib.pdf2imgs_utils', 'popdf.lib.pdf_exceptions', 'popdf.lib.pdfdecrypt_utils', 'popdf.lib.split4pdf_utils']
IMPORT_CHECK = r"(?<![\w.])(?:popdf)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

POPDF_HELP = [
    "# popdf - مكتبة popdf للغة APL",
]

_POPDF_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _popdf_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in POPDF_CONSTS:
        return POPDF_CONSTS[word]
    if word in POPDF_FUNCS:
        return POPDF_FUNCS[word] + (open_paren or "")
    return match.group(0)


def POPDF_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _POPDF_TOKEN.sub(_popdf_replace, text)
