#!/bin/bash

# Base UI 文档下载脚本
# 下载所有 md 文件到 base-ui-docs 目录

BASE_URL="https://base-ui.com"
OUTPUT_DIR="/Users/qfpqhyl/Desktop/Repo/MindFlow/base-ui-docs"

# 创建目录结构
mkdir -p "$OUTPUT_DIR/overview"
mkdir -p "$OUTPUT_DIR/handbook"
mkdir -p "$OUTPUT_DIR/components"
mkdir -p "$OUTPUT_DIR/utils"

# Overview 文件
curl -s "$BASE_URL/react/overview/quick-start.md" -o "$OUTPUT_DIR/overview/quick-start.md"
curl -s "$BASE_URL/react/overview/accessibility.md" -o "$OUTPUT_DIR/overview/accessibility.md"
curl -s "$BASE_URL/react/overview/releases.md" -o "$OUTPUT_DIR/overview/releases.md"
curl -s "$BASE_URL/react/overview/about.md" -o "$OUTPUT_DIR/overview/about.md"

# Handbook 文件
curl -s "$BASE_URL/react/handbook/styling.md" -o "$OUTPUT_DIR/handbook/styling.md"
curl -s "$BASE_URL/react/handbook/animation.md" -o "$OUTPUT_DIR/handbook/animation.md"
curl -s "$BASE_URL/react/handbook/composition.md" -o "$OUTPUT_DIR/handbook/composition.md"
curl -s "$BASE_URL/react/handbook/customization.md" -o "$OUTPUT_DIR/handbook/customization.md"
curl -s "$BASE_URL/react/handbook/typescript.md" -o "$OUTPUT_DIR/handbook/typescript.md"

# Components 文件
curl -s "$BASE_URL/react/components/accordion.md" -o "$OUTPUT_DIR/components/accordion.md"
curl -s "$BASE_URL/react/components/alert-dialog.md" -o "$OUTPUT_DIR/components/alert-dialog.md"
curl -s "$BASE_URL/react/components/autocomplete.md" -o "$OUTPUT_DIR/components/autocomplete.md"
curl -s "$BASE_URL/react/components/avatar.md" -o "$OUTPUT_DIR/components/avatar.md"
curl -s "$BASE_URL/react/components/checkbox.md" -o "$OUTPUT_DIR/components/checkbox.md"
curl -s "$BASE_URL/react/components/checkbox-group.md" -o "$OUTPUT_DIR/components/checkbox-group.md"
curl -s "$BASE_URL/react/components/collapsible.md" -o "$OUTPUT_DIR/components/collapsible.md"
curl -s "$BASE_URL/react/components/combobox.md" -o "$OUTPUT_DIR/components/combobox.md"
curl -s "$BASE_URL/react/components/context-menu.md" -o "$OUTPUT_DIR/components/context-menu.md"
curl -s "$BASE_URL/react/components/dialog.md" -o "$OUTPUT_DIR/components/dialog.md"
curl -s "$BASE_URL/react/components/field.md" -o "$OUTPUT_DIR/components/field.md"
curl -s "$BASE_URL/react/components/fieldset.md" -o "$OUTPUT_DIR/components/fieldset.md"
curl -s "$BASE_URL/react/components/form.md" -o "$OUTPUT_DIR/components/form.md"
curl -s "$BASE_URL/react/components/input.md" -o "$OUTPUT_DIR/components/input.md"
curl -s "$BASE_URL/react/components/menu.md" -o "$OUTPUT_DIR/components/menu.md"
curl -s "$BASE_URL/react/components/menubar.md" -o "$OUTPUT_DIR/components/menubar.md"
curl -s "$BASE_URL/react/components/meter.md" -o "$OUTPUT_DIR/components/meter.md"
curl -s "$BASE_URL/react/components/navigation-menu.md" -o "$OUTPUT_DIR/components/navigation-menu.md"
curl -s "$BASE_URL/react/components/number-field.md" -o "$OUTPUT_DIR/components/number-field.md"
curl -s "$BASE_URL/react/components/popover.md" -o "$OUTPUT_DIR/components/popover.md"
curl -s "$BASE_URL/react/components/preview-card.md" -o "$OUTPUT_DIR/components/preview-card.md"
curl -s "$BASE_URL/react/components/progress.md" -o "$OUTPUT_DIR/components/progress.md"
curl -s "$BASE_URL/react/components/radio.md" -o "$OUTPUT_DIR/components/radio.md"
curl -s "$BASE_URL/react/components/scroll-area.md" -o "$OUTPUT_DIR/components/scroll-area.md"
curl -s "$BASE_URL/react/components/select.md" -o "$OUTPUT_DIR/components/select.md"
curl -s "$BASE_URL/react/components/separator.md" -o "$OUTPUT_DIR/components/separator.md"
curl -s "$BASE_URL/react/components/slider.md" -o "$OUTPUT_DIR/components/slider.md"
curl -s "$BASE_URL/react/components/switch.md" -o "$OUTPUT_DIR/components/switch.md"
curl -s "$BASE_URL/react/components/tabs.md" -o "$OUTPUT_DIR/components/tabs.md"
curl -s "$BASE_URL/react/components/toast.md" -o "$OUTPUT_DIR/components/toast.md"
curl -s "$BASE_URL/react/components/toggle.md" -o "$OUTPUT_DIR/components/toggle.md"
curl -s "$BASE_URL/react/components/toggle-group.md" -o "$OUTPUT_DIR/components/toggle-group.md"
curl -s "$BASE_URL/react/components/toolbar.md" -o "$OUTPUT_DIR/components/toolbar.md"
curl -s "$BASE_URL/react/components/tooltip.md" -o "$OUTPUT_DIR/components/tooltip.md"

# Utilities 文件
curl -s "$BASE_URL/react/utils/direction-provider.md" -o "$OUTPUT_DIR/utils/direction-provider.md"
curl -s "$BASE_URL/react/utils/use-render.md" -o "$OUTPUT_DIR/utils/use-render.md"

echo "下载完成！"
