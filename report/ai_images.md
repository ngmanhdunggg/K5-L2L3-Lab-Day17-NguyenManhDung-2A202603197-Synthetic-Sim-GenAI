# Ảnh sinh bằng AI — bản V3

OpenAI ImageGen | V3 | 20 PNG | 1672 x 941 px | G1–G5: 4 PNG/nhóm.

[Kịch bản và prompt](generation_prompts.json) (prompt gốc khi có bản ghi; kịch bản tham chiếu cho các mục còn lại).

G1: bus ở lề trái, đầu xe hướng về camera, học sinh xuất hiện ở đuôi xa. Mức che khuất được đánh giá bằng mắt từ ảnh tĩnh. Các bản nháp lệch phía đỗ hoặc không đạt mức che khuất mong muốn đã được thay thế.

- So với ảnh CARLA, ảnh AI hơn gì và kém gì: ảnh AI đa dạng bối cảnh Việt Nam, nhà ống, biển hiệu, xe máy, quần áo, mưa và ánh sáng hơn lô bus/người lặp lại. Tuy nhiên ảnh AI không có trạng thái vật lý, quỹ đạo, depth hay mask chuẩn từ bộ mô phỏng; không đảm bảo vật thể nhất quán qua thời gian và phải gán nhãn riêng. CARLA kiểm soát được tham số/seed và xuất instance mask, visibility; chất lượng lô đang review còn hạn chế ở vị trí xe và độ đa dạng tương tác.

YOLO11s: 174 box sơ bộ. Sau rà bằng mắt, Codex loại 27 box và đổi lớp một van từ bus sang car. [XML V3](../ai_images/boxes.xml) có 147 box (73 person, 58 car, 16 bus). Box nền xa có thể còn cần rà thêm.

![V3](ai_contact_sheet.jpg)

| PNG | Box | Ghi chú | Overlay |
|---|---:|---|---|
| [g1_01.png](../ai_images/g1_01.png) | 2 | Bus xanh b?n tr?i, h?c sinh ch? l? m?t ph?n c?nh ?u?i xa. | [Overlay](ai_label_preview/g1_01.jpg) |
| [g1_02.png](../ai_images/g1_02.png) | 3 | Bus tr?ng g?n tr??ng, h?c sinh ?o v?ng b? che ? ?u?i xe. | [Overlay](ai_label_preview/g1_02.jpg) |
| [g1_03.png](../ai_images/g1_03.png) | 6 | Bus xanh d??i h?ng c?y, h?c sinh l? ph?n l?n c? th?. | [Overlay](ai_label_preview/g1_03.jpg) |
| [g1_04.png](../ai_images/g1_04.png) | 3 | Bus cam cu?i chi?u, h?c sinh ?? l? to?n th?n g?n m?p xe. | [Overlay](ai_label_preview/g1_04.jpg) |
| [g2_01.png](../ai_images/g2_01.png) | 9 | Hai ng??i c?m ? tr?n v?ch sang ???ng, sedan tr?ng ti?n c?nh. | [Overlay](ai_label_preview/g2_01.jpg) |
| [g2_02.png](../ai_images/g2_02.png) | 5 | Ba ng??i ?o m?a, ng??i ?o h?ng b? sedan ?? che ph?n d??i. | [Overlay](ai_label_preview/g2_02.jpg) |
| [g2_03.png](../ai_images/g2_03.png) | 9 | Ng??i c?m ? g?n kho?ng m? d?i ph?n c?ch, hai ng??i tr?n v?a h?. | [Overlay](ai_label_preview/g2_03.jpg) |
| [g2_04.png](../ai_images/g2_04.png) | 6 | Hai ng??i ?o m?a t?i ?? N?ng, van tr?ng trong ? ?? v? bus v?ng ? xa. | [Overlay](ai_label_preview/g2_04.jpg) |
| [g3_01.png](../ai_images/g3_01.png) | 5 | ??u ng??i l? tr?n n?c sedan b?c, hai ng??i kh?c nh?n r?. | [Overlay](ai_label_preview/g3_01.jpg) |
| [g3_02.png](../ai_images/g3_02.png) | 6 | Ng??i xu?t hi?n c?nh ??u xa c?a van tr?ng trong ng? c? c?a h?ng. | [Overlay](ai_label_preview/g3_02.jpg) |
| [g3_03.png](../ai_images/g3_03.png) | 5 | Xe t?i v? sedan hai b?n ???ng cong, ng??i qua ???ng hi?n to?n th?n. | [Overlay](ai_label_preview/g3_03.jpg) |
| [g3_04.png](../ai_images/g3_04.png) | 7 | B?n ng??i ? c?c kho?ng c?ch kh?c nhau, m?t ng??i b? van m?u kem che. | [Overlay](ai_label_preview/g3_04.jpg) |
| [g4_01.png](../ai_images/g4_01.png) | 4 | S??ng l?m gi?m t??ng ph?n c?a bus v? ng??i ? xa. | [Overlay](ai_label_preview/g4_01.jpg) |
| [g4_02.png](../ai_images/g4_02.png) | 5 | N?ng g?c tr?i t?o b?ng d?i, hai ng??i ? hai kho?ng c?ch. | [Overlay](ai_label_preview/g4_02.jpg) |
| [g4_03.png](../ai_images/g4_03.png) | 4 | S??ng d?y, hai ng??i ven ???ng tr?i, xe kh?ch nh? v? hatchback t?ch bi?t. | [Overlay](ai_label_preview/g4_03.jpg) |
| [g4_04.png](../ai_images/g4_04.png) | 8 | Ng??i qua v?ch hi?n d??i d?ng b?ng t?i c?ng bus xanh v? sedan tr?ng. | [Overlay](ai_label_preview/g4_04.jpg) |
| [g5_01.png](../ai_images/g5_01.png) | 13 | Xe bu?t xanh b?n tr?i, nhi?u ? t? v? ng??i l?i xe m?y. | [Overlay](ai_label_preview/g5_01.jpg) |
| [g5_02.png](../ai_images/g5_02.png) | 18 | Hai ng??i qua v?ch, xe m?y ??i ??n ??, van v? bus t?ch bi?t. | [Overlay](ai_label_preview/g5_02.jpg) |
| [g5_03.png](../ai_images/g5_03.png) | 13 | Hai ng??i tr?n v?a h? b? ? t? ?? trong ? che ph?n d??i. | [Overlay](ai_label_preview/g5_03.jpg) |
| [g5_04.png](../ai_images/g5_04.png) | 16 | Hai ng??i b?ng qua v?ch l?c ch?ng v?ng, xe m?y ch? b?n ph?i. | [Overlay](ai_label_preview/g5_04.jpg) |

[Chi tiết lượt rà](ai_label_review.json) · [Kiểm tra cấu trúc](validation.json)
