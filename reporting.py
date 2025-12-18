from matplotlib.backends.backend_pdf import PdfPages
import matplotlib.pyplot as plt
import os
from textwrap import wrap
from builder import build_anomaly_summary


def generate_pdf_report(df, figdir, outdir, ticker):
    os.makedirs(outdir, exist_ok=True)
    pdf_path = os.path.join(outdir, f"{ticker}_FDA_Report.pdf")

    with PdfPages(pdf_path) as pdf:
        # Build anomaly summary text
        summary_df = build_anomaly_summary(df)

        lines = ["Anomaly Summary", "-" * 60]
        for _, r in summary_df.iterrows():
            lines.append(
                f"• {int(r['Year'])}: {r['Primary Signal']} "
                f"(ML Anomaly: {r['ML Anomaly']})"
            )

        # Wrap text so it never overflows page width
        wrapped_lines = []
        for line in lines:
            wrapped_lines.extend(wrap(line, width=85) or [""])

        summary_text = "\n".join(wrapped_lines)

        # Page 1: Title + Summary
        fig, ax = plt.subplots(figsize=(8.27, 11))  # A4 portrait
        ax.axis("off")

        ax.text(
            0.5,
            0.97,
            f"Fraud Detection Report\n{ticker}",
            fontsize=18,
            ha="center",
            va="top",
            weight="bold",
        )

        ax.text(0.05, 0.90, summary_text, fontsize=10, va="top", family="monospace")

        pdf.savefig(fig)
        plt.close(fig)

        # Chart pages
        ax.text(0.05, 0.85, summary_text, fontsize=10, va="top", family="monospace")
        # Page 1
        # fig, ax = plt.subplots(figsize=(8.27, 11))
        # ax.axis("off")
        # ax.text(0.05, 0.95, f"Fraud Detection Report\n{ticker}", fontsize=16)
        # pdf.savefig(fig)
        # plt.close()

        charts = [
            f"{ticker}_rev_net.png",
            f"{ticker}_de_ratio_anom.png",
            f"{ticker}_ml_anom.png",
        ]

        for c in charts:
            img_path = os.path.join(figdir, c)
            fig = plt.figure(figsize=(11, 8))
            img = plt.imread(img_path)
            plt.imshow(img)
            plt.axis("off")
            pdf.savefig(fig)
            plt.close()

    return pdf_path
