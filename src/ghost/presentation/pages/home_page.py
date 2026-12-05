from pathlib import Path

from PySide6.QtCore import Qt
from PySide6.QtWidgets import (
    QWidget,
    QVBoxLayout,
    QFrame,
    QLabel,
    QSizePolicy,
    QScrollArea,
    QGridLayout
)

from ghost.presentation.resources.styles import colors, dimensions, typography
from ghost.presentation.widgets.tool_card import ToolCard
from ghost.presentation.resources.tool_catalog import get_tool_by_id



class HomePage(QWidget):

    def __init__(self):
        super().__init__()

        main_layout = QVBoxLayout(self)
        main_layout.setContentsMargins(0, 0, 0, 0)

        scroll_area = QScrollArea()
        scroll_area.setWidgetResizable(True)
        scroll_area.setFrameShape(QScrollArea.Shape.NoFrame)

        content_widget = QWidget()
        content_widget.setAttribute(
            Qt.WidgetAttribute.WA_StyledBackground, True
        )
        content_widget.setStyleSheet(
            f"background-color: {colors.APP_BACKGROUND};"
        )

        layout = QVBoxLayout(content_widget)

        scroll_area.setWidget(content_widget)
        main_layout.addWidget(scroll_area)

        layout.setContentsMargins(
            dimensions.SPACE_3XL,
            dimensions.SPACE_3XL,
            dimensions.SPACE_3XL,
            dimensions.SPACE_2XL
        )

        layout.setSpacing(dimensions.SPACE_SM)
        layout.setAlignment(Qt.AlignmentFlag.AlignTop)

        welcome_section = self.create_welcome_section()
        layout.addWidget(welcome_section)

        layout.addSpacing(dimensions.SPACE_XL)

        getting_started_section = self.create_getting_started_section()
        layout.addWidget(getting_started_section)

        layout.addSpacing(dimensions.SPACE_LG)
        layout.addWidget(self.create_section_divider())
        layout.addSpacing(dimensions.SPACE_LG)


        recent_files_section = self.create_recent_files_section()
        layout.addWidget(recent_files_section)

        layout.addSpacing(dimensions.SPACE_XL)

        helpful_tip_section = self.create_helpful_tip_section()
        layout.addWidget(helpful_tip_section)

    def create_welcome_section(self):
        section = QWidget()
        layout = QVBoxLayout(section)

        heading = QLabel("Give your documents a little peace.")

        heading.setStyleSheet(f"""
            color: {colors.TEXT_PRIMARY};
            font-family: "{typography.FONT_FAMILY}";
            font-size: {typography.SIZE_HEADING}px;
            font-weight: {typography.WEIGHT_SEMIBOLD};
        """)

        heading.setSizePolicy(
            QSizePolicy.Policy.Preferred,
            QSizePolicy.Policy.Fixed
        )

        layout.addWidget(heading)

        description = QLabel(
            "Simple tools to manage your documents, right on your desktop."
        )

        description.setStyleSheet(f"""
            color: {colors.TEXT_SECONDARY};
            font-family: "{typography.FONT_FAMILY}";
            font-size: {typography.SIZE_BODY}px;
            font-weight: {typography.WEIGHT_NORMAL};
        """)

        description.setSizePolicy(
            QSizePolicy.Policy.Preferred,
            QSizePolicy.Policy.Fixed
        )

        layout.addWidget(description)

        return section
        
    def create_getting_started_section(self):
        section = QWidget()
        layout = QVBoxLayout(section)

        getting_started_tools = [
            get_tool_by_id("merge_pdf"),
            get_tool_by_id("compress_pdf"),
            get_tool_by_id("images_to_pdf")
        ]

        heading = QLabel("Getting Started")

        heading.setStyleSheet(f"""
            color: {colors.TEXT_PRIMARY};
            font-family: "{typography.FONT_FAMILY}";
            font-size: {typography.SIZE_SECTION}px;
            font-weight: {typography.WEIGHT_SEMIBOLD};
        """)

        layout.addWidget(heading)

        description = QLabel(
            "Not sure where to begin? Here are a few things you can try."
        )

        description.setStyleSheet(f"""
            color: {colors.TEXT_SECONDARY};
            font-family: "{typography.FONT_FAMILY}";
            font-size: {typography.SIZE_BODY}px;
            font-weight: {typography.WEIGHT_NORMAL};
        """)

        layout.addWidget(description)

        tools_layout = QGridLayout()
        tools_layout.setHorizontalSpacing(dimensions.SPACE_LG)
        tools_layout.setVerticalSpacing(dimensions.SPACE_LG)

        tools_layout.setColumnStretch(0, 1)
        tools_layout.setColumnStretch(1, 1)
        tools_layout.setColumnStretch(2, 1)

        for index, tool in enumerate(getting_started_tools):
            icon_path = (
                Path(__file__).resolve().parents[1]
                / "resources"
                / "icons"
                / f"{tool['icon']}.svg"
            )

            card = ToolCard(
                tool["title"],
                tool["description"],
                icon_path
            )

            card.setMaximumWidth(360)

            row = index // 3
            column = index % 3

            tools_layout.addWidget(card, row, column)

        layout.addLayout(tools_layout)

        return section

    
    def create_recent_files_section(self):
        section = QWidget()
        layout = QVBoxLayout(section)

        heading = QLabel("Recent Files")

        heading.setStyleSheet(f"""
            color: {colors.TEXT_PRIMARY};
            font-family: "{typography.FONT_FAMILY}";
            font-size: {typography.SIZE_SECTION}px;
            font-weight: {typography.WEIGHT_SEMIBOLD};
        """)

        layout.addWidget(heading)

        description = QLabel(
            "Your recently processed documents will appear here."
        )

        description.setStyleSheet(f"""
            color: {colors.TEXT_SECONDARY};
            font-family: "{typography.FONT_FAMILY}";
            font-size: {typography.SIZE_BODY}px;
            font-weight: {typography.WEIGHT_NORMAL};
        """)

        layout.addWidget(description)

        empty_state = QLabel(
            "No recent files yet. Your processed documents will appear here."
        )

        empty_state.setAlignment(Qt.AlignmentFlag.AlignCenter)
        empty_state.setStyleSheet(f"""
            color: {colors.TEXT_SECONDARY};
            font-family: "{typography.FONT_FAMILY}";
            font-size: {typography.SIZE_BODY}px;
            background-color: {colors.SURFACE_BACKGROUND};
            border: 1px solid {colors.BORDER};
            border-radius: 10px;
            padding: 28px;
        """)

        layout.addWidget(empty_state)

        return section


    def create_helpful_tip_section(self):
        section = QWidget()
        layout = QVBoxLayout(section)

        layout.setContentsMargins(
            dimensions.SPACE_LG,
            dimensions.SPACE_MD,
            dimensions.SPACE_LG,
            dimensions.SPACE_MD
        )

        section.setStyleSheet(f"""
            background-color: {colors.SURFACE_BACKGROUND};
            border: 1px solid {colors.BORDER};
            border-radius: 10px;
        """)

        heading = QLabel("A little tip")

        heading.setStyleSheet(f"""
            color: {colors.TEXT_PRIMARY};
            font-family: "{typography.FONT_FAMILY}";
            font-size: {typography.SIZE_BODY}px;
            font-weight: {typography.WEIGHT_SEMIBOLD};
            border: none;
            background: transparent;
        """)

        layout.addWidget(heading)

        description = QLabel(
            "Your original files stay untouched. Ghost saves processed "
            "documents separately, keeping your source files safe."
        )

        description.setWordWrap(True)

        description.setStyleSheet(f"""
            color: {colors.TEXT_SECONDARY};
            font-family: "{typography.FONT_FAMILY}";
            font-size: {typography.SIZE_BODY}px;
            font-weight: {typography.WEIGHT_NORMAL};
            border: none;
            background: transparent;
        """)

        layout.addWidget(description)

        return section

    def create_section_divider(self):
        divider = QFrame()

        divider.setFrameShape(QFrame.Shape.HLine)
        divider.setFrameShadow(QFrame.Shadow.Plain)

        divider.setStyleSheet(f"""
            color: {colors.BORDER};
            background-color: {colors.BORDER};
            border: none;
            max-height: 1px;
        """)

        return divider



