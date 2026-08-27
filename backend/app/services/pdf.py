import os
from pathlib import Path
from typing import Optional
from reportlab.lib.pagesizes import letter
from reportlab.lib import colors
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle,
    HRFlowable, KeepTogether, PageBreak
)
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.enums import TA_CENTER, TA_LEFT, TA_RIGHT
from app.config import settings
from app.models import Story


class PDFService:
    def __init__(self):
        self.exports_dir: Path = settings.EXPORTS_PATH
        self.exports_dir.mkdir(parents=True, exist_ok=True)

    def generate_storyboard_pdf(self, story: Story) -> Path:
        """Generates a multi-page publication-ready educational storyboard PDF using ReportLab."""
        pdf_path = self.exports_dir / f"story_{story.id}.pdf"

        doc = SimpleDocTemplate(
            str(pdf_path),
            pagesize=letter,
            rightMargin=36,
            leftMargin=36,
            topMargin=36,
            bottomMargin=36
        )

        styles = getSampleStyleSheet()

        # Custom high-typography styles
        title_style = ParagraphStyle(
            "DocTitle",
            parent=styles["Normal"],
            fontName="Helvetica-Bold",
            fontSize=22,
            leading=26,
            textColor=colors.HexColor("#0F172A"),
            alignment=TA_CENTER
        )

        subtitle_style = ParagraphStyle(
            "DocSubtitle",
            parent=styles["Normal"],
            fontName="Helvetica-Bold",
            fontSize=11,
            leading=15,
            textColor=colors.HexColor("#4F46E5"),
            alignment=TA_CENTER
        )

        section_heading = ParagraphStyle(
            "SectionHeading",
            parent=styles["Normal"],
            fontName="Helvetica-Bold",
            fontSize=14,
            leading=18,
            textColor=colors.HexColor("#1E293B"),
            spaceBefore=10,
            spaceAfter=6
        )

        body_style = ParagraphStyle(
            "DocBody",
            parent=styles["Normal"],
            fontName="Helvetica",
            fontSize=9.5,
            leading=13,
            textColor=colors.HexColor("#334155")
        )

        panel_title = ParagraphStyle(
            "PanelTitle",
            parent=styles["Normal"],
            fontName="Helvetica-Bold",
            fontSize=12,
            leading=15,
            textColor=colors.HexColor("#0F172A")
        )

        concept_badge = ParagraphStyle(
            "ConceptBadge",
            parent=styles["Normal"],
            fontName="Helvetica-Bold",
            fontSize=8.5,
            leading=11,
            textColor=colors.HexColor("#0284C7")
        )

        dialogue_speaker = ParagraphStyle(
            "DialogueSpeaker",
            parent=styles["Normal"],
            fontName="Helvetica-Bold",
            fontSize=9,
            leading=12,
            textColor=colors.HexColor("#7C3AED")
        )

        dialogue_text = ParagraphStyle(
            "DialogueText",
            parent=styles["Normal"],
            fontName="Helvetica-Oblique",
            fontSize=9,
            leading=12,
            textColor=colors.HexColor("#1E293B")
        )

        takeaway_style = ParagraphStyle(
            "TakeawayText",
            parent=styles["Normal"],
            fontName="Helvetica-Bold",
            fontSize=8.5,
            leading=12,
            textColor=colors.HexColor("#065F46")
        )

        elements = []

        # Header Title
        elements.append(Spacer(1, 10))
        elements.append(Paragraph(story.title, title_style))
        elements.append(Spacer(1, 4))
        elements.append(
            Paragraph(
                f"Topic: {story.topic} &nbsp;|&nbsp; Target: {story.learner_profile.age_group} &nbsp;|&nbsp; Level: {story.learner_profile.difficulty} &nbsp;|&nbsp; Style: {story.learner_profile.visual_style}",
                subtitle_style
            )
        )
        elements.append(Spacer(1, 8))
        elements.append(HRFlowable(width="100%", thickness=1.5, color=colors.HexColor("#6366F1"), spaceBefore=4, spaceAfter=12))

        # Synopsis Card
        summary_table = Table(
            [[Paragraph(f"<b>Story Synopsis:</b> {story.summary}", body_style)]],
            colWidths=[540]
        )
        summary_table.setStyle(TableStyle([
            ("BACKGROUND", (0, 0), (-1, -1), colors.HexColor("#F8FAFC")),
            ("BOX", (0, 0), (-1, -1), 1, colors.HexColor("#E2E8F0")),
            ("PADDING", (0, 0), (-1, -1), 8),
            ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
        ]))
        elements.append(summary_table)
        elements.append(Spacer(1, 10))

        # Learning Objectives (Bloom's Taxonomy)
        if story.learning_objectives:
            elements.append(Paragraph("Learning Objectives", section_heading))
            obj_rows = []
            for obj in story.learning_objectives:
                bloom_tag = f"<font color='#4F46E5'><b>[{obj.bloom_level.upper()}]</b></font>" if obj.bloom_level else ""
                obj_rows.append([
                    Paragraph(f"{bloom_tag} <b>{obj.concept}:</b> {obj.description}", body_style)
                ])
            obj_table = Table(obj_rows, colWidths=[540])
            obj_table.setStyle(TableStyle([
                ("BACKGROUND", (0, 0), (-1, -1), colors.HexColor("#F5F3FF")),
                ("BOX", (0, 0), (-1, -1), 0.5, colors.HexColor("#DDD6FE")),
                ("INNERGRID", (0, 0), (-1, -1), 0.5, colors.HexColor("#EDE9FE")),
                ("PADDING", (0, 0), (-1, -1), 6),
                ("VALIGN", (0, 0), (-1, -1), "TOP"),
            ]))
            elements.append(obj_table)
            elements.append(Spacer(1, 12))

        # Character Bible Summary
        if story.characters:
            elements.append(Paragraph("Featured Characters", section_heading))
            char_cells = []
            for c in story.characters[:3]:
                char_text = f"<b>{c.name}</b> ({c.role})<br/><font color='#64748B' size='8'>{c.appearance} — {c.teaching_role}</font>"
                char_cells.append(Paragraph(char_text, body_style))
            
            # Pad to 3 columns if needed
            while len(char_cells) < 3:
                char_cells.append(Paragraph("", body_style))

            char_table = Table([char_cells], colWidths=[180, 180, 180])
            char_table.setStyle(TableStyle([
                ("BACKGROUND", (0, 0), (-1, -1), colors.HexColor("#F1F5F9")),
                ("BOX", (0, 0), (-1, -1), 0.5, colors.HexColor("#CBD5E1")),
                ("INNERGRID", (0, 0), (-1, -1), 0.5, colors.HexColor("#CBD5E1")),
                ("PADDING", (0, 0), (-1, -1), 6),
                ("VALIGN", (0, 0), (-1, -1), "TOP"),
            ]))
            elements.append(char_table)
            elements.append(Spacer(1, 14))

        # Scene Panels (Grid Layout)
        elements.append(Paragraph("Storyboard Panels", section_heading))
        elements.append(HRFlowable(width="100%", thickness=0.5, color=colors.HexColor("#CBD5E1"), spaceBefore=2, spaceAfter=10))

        for sc in story.scenes:
            dialogue_flow = []
            for d in sc.dialogue[:2]:
                dialogue_flow.append(Paragraph(f"<b>{d.speaker}:</b> \"{d.text}\"", dialogue_text))

            left_content = [
                Paragraph(f"PANEL {sc.scene_number}: {sc.title}", panel_title),
                Spacer(1, 3),
                Paragraph(f"CONCEPT: <b>{sc.learning_concept}</b>", concept_badge),
                Spacer(1, 4),
                Paragraph(f"<b>Narration:</b> {sc.narration}", body_style),
            ]
            if dialogue_flow:
                left_content.append(Spacer(1, 4))
                left_content.extend(dialogue_flow)

            right_content = [
                Paragraph(f"<b>Key Takeaway:</b> {sc.explanation.key_takeaway}", takeaway_style),
                Spacer(1, 4),
                Paragraph(f"<font color='#64748B'><b>What's happening:</b> {sc.explanation.what_is_happening}</font>", body_style),
                Spacer(1, 3),
                Paragraph(f"<font color='#64748B'><b>Why it matters:</b> {sc.explanation.why_it_matters}</font>", body_style),
            ]

            scene_box = Table(
                [[
                    left_content,
                    right_content
                ]],
                colWidths=[310, 230]
            )
            scene_box.setStyle(TableStyle([
                ("BACKGROUND", (0, 0), (-1, -1), colors.HexColor("#FFFFFF")),
                ("BOX", (0, 0), (-1, -1), 1, colors.HexColor("#E2E8F0")),
                ("INNERGRID", (0, 0), (-1, -1), 0.5, colors.HexColor("#F1F5F9")),
                ("PADDING", (0, 0), (-1, -1), 8),
                ("VALIGN", (0, 0), (-1, -1), "TOP"),
            ]))

            elements.append(KeepTogether([scene_box, Spacer(1, 8)]))

        # Educational Takeaways Summary Page / Section
        elements.append(Spacer(1, 10))
        elements.append(Paragraph("What You Learned", section_heading))
        elements.append(HRFlowable(width="100%", thickness=0.5, color=colors.HexColor("#CBD5E1"), spaceBefore=2, spaceAfter=8))

        summary_bullets = []
        for item in story.learning_summary:
            summary_bullets.append([
                Paragraph("<font color='#10B981'><b>✓</b></font>", body_style),
                Paragraph(f"<b>{item}</b>", body_style)
            ])

        if summary_bullets:
            takeaway_table = Table(summary_bullets, colWidths=[24, 516])
            takeaway_table.setStyle(TableStyle([
                ("VALIGN", (0, 0), (-1, -1), "TOP"),
                ("PADDING", (0, 0), (-1, -1), 4),
            ]))
            elements.append(takeaway_table)

        doc.build(elements)
        return pdf_path


pdf_service = PDFService()
