# Ảnh sinh bằng AI — bản V3

OpenAI ImageGen | V3 | 20 PNG | 1672 x 941 px | G1–G5: 4 PNG/nhóm.

[Kịch bản và prompt](generation_prompts.json) (prompt gốc khi có bản ghi; kịch bản tham chiếu cho các mục còn lại).

G1: bus ở lề trái, đầu xe hướng về camera, học sinh xuất hiện ở đuôi xa. Mức che khuất được đánh giá bằng mắt từ ảnh tĩnh. Các bản nháp lệch phía đỗ hoặc không đạt mức che khuất mong muốn đã được thay thế.

- So với ảnh CARLA, ảnh AI hơn gì và kém gì: ảnh AI đa dạng bối cảnh Việt Nam, nhà ống, biển hiệu, xe máy, quần áo, mưa và ánh sáng hơn lô bus/người lặp lại. Tuy nhiên ảnh AI không có trạng thái vật lý, quỹ đạo, depth hay mask chuẩn từ bộ mô phỏng; không đảm bảo vật thể nhất quán qua thời gian và phải gán nhãn riêng. CARLA kiểm soát được tham số/seed và xuất instance mask, visibility; chất lượng lô đang review còn hạn chế ở vị trí xe và độ đa dạng tương tác.

YOLO11s: 174 box sơ bộ. Sau rà bằng mắt, Codex loại 27 box và đổi lớp một van từ bus sang car. [XML V3](../ai_images/boxes.xml) có 147 box (73 person, 58 car, 16 bus). Box nền xa có thể còn cần rà thêm.

![V3](ai_contact_sheet.jpg)

| PNG | Box | Ghi chú | Overlay |
|---|---:|---|---|
| [g1_01.png](../ai_images/g1_01.png) | 2 | Xe buýt xanh bên trái, học sinh chỉ lộ một phần cạnh đuôi xa. | [Overlay](ai_label_preview/g1_01.jpg) |
| [g1_02.png](../ai_images/g1_02.png) | 3 | Xe buýt trắng gần trường, học sinh áo vàng bị che ở đuôi xe. | [Overlay](ai_label_preview/g1_02.jpg) |
| [g1_03.png](../ai_images/g1_03.png) | 6 | Xe buýt xanh dưới hàng cây, học sinh lộ phần lớn cơ thể. | [Overlay](ai_label_preview/g1_03.jpg) |
| [g1_04.png](../ai_images/g1_04.png) | 3 | Xe buýt cam cuối chiều, học sinh đã lộ toàn thân gần mép xe. | [Overlay](ai_label_preview/g1_04.jpg) |
| [g2_01.png](../ai_images/g2_01.png) | 9 | Hai người cầm ô trên vạch sang đường, sedan trắng ở tiền cảnh. | [Overlay](ai_label_preview/g2_01.jpg) |
| [g2_02.png](../ai_images/g2_02.png) | 5 | Ba người mặc áo mưa, người áo hồng bị sedan đỏ che phần dưới. | [Overlay](ai_label_preview/g2_02.jpg) |
| [g2_03.png](../ai_images/g2_03.png) | 9 | Người cầm ô gần khoảng mở của dải phân cách, hai người trên vỉa hè. | [Overlay](ai_label_preview/g2_03.jpg) |
| [g2_04.png](../ai_images/g2_04.png) | 6 | Hai người mặc áo mưa tại Đà Nẵng, van trắng trong ô đỗ và xe buýt vàng ở xa. | [Overlay](ai_label_preview/g2_04.jpg) |
| [g3_01.png](../ai_images/g3_01.png) | 5 | Đầu người ló trên nóc sedan bạc, hai người khác nhìn rõ. | [Overlay](ai_label_preview/g3_01.jpg) |
| [g3_02.png](../ai_images/g3_02.png) | 6 | Người xuất hiện cạnh đầu xa của van trắng trong ngõ có cửa hàng. | [Overlay](ai_label_preview/g3_02.jpg) |
| [g3_03.png](../ai_images/g3_03.png) | 5 | Xe tải và sedan ở hai bên đường cong, người qua đường hiện toàn thân. | [Overlay](ai_label_preview/g3_03.jpg) |
| [g3_04.png](../ai_images/g3_04.png) | 7 | Bốn người ở các khoảng cách khác nhau, một người bị van màu kem che. | [Overlay](ai_label_preview/g3_04.jpg) |
| [g4_01.png](../ai_images/g4_01.png) | 4 | Sương làm giảm tương phản của xe buýt và người ở xa. | [Overlay](ai_label_preview/g4_01.jpg) |
| [g4_02.png](../ai_images/g4_02.png) | 5 | Nắng từ góc trái tạo bóng dài, hai người ở hai khoảng cách. | [Overlay](ai_label_preview/g4_02.jpg) |
| [g4_03.png](../ai_images/g4_03.png) | 4 | Sương dày, hai người ven đường bên trái, xe khách nhỏ và hatchback tách biệt. | [Overlay](ai_label_preview/g4_03.jpg) |
| [g4_04.png](../ai_images/g4_04.png) | 8 | Người qua vạch hiện dưới dạng bóng tối, cạnh xe buýt xanh và sedan trắng. | [Overlay](ai_label_preview/g4_04.jpg) |
| [g5_01.png](../ai_images/g5_01.png) | 13 | Xe buýt xanh bên trái, nhiều ô tô và người lái xe máy. | [Overlay](ai_label_preview/g5_01.jpg) |
| [g5_02.png](../ai_images/g5_02.png) | 18 | Hai người qua vạch, xe máy đợi đèn đỏ, van và xe buýt tách biệt. | [Overlay](ai_label_preview/g5_02.jpg) |
| [g5_03.png](../ai_images/g5_03.png) | 13 | Ô tô trong ô đỗ che phần dưới của hai người trên vỉa hè. | [Overlay](ai_label_preview/g5_03.jpg) |
| [g5_04.png](../ai_images/g5_04.png) | 16 | Hai người băng qua vạch lúc chạng vạng, xe máy chờ bên phải. | [Overlay](ai_label_preview/g5_04.jpg) |

[Chi tiết lượt rà](ai_label_review.json) · [Kiểm tra cấu trúc](validation.json)
