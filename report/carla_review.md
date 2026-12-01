# Report review lô ảnh CARLA

Kịch bản của lô: xem [SCENARIO.md](../SCENARIO.md). Tôi đối chiếu ảnh RGB với overlay và `labels_carla/objects.json`; không dùng nhãn cũ `v1.json`. Visibility là tỷ lệ pixel nhìn thấy, không phải độ tin cậy nhãn hay độ sáng. Các đề xuất dưới đây là phương án chạy sau, chưa phải kết quả đã chạy lại.

## 01. 0043cbf5.png

![0043cbf5.png](../data/class_pack/road/qc/rgb/0043cbf5.png)

![nhãn 0043cbf5.png](../labels_carla/overlay/0043cbf5.png)

- Hiện trạng: Xe buýt nằm ngang đường trước dãy nhà đỏ, người đi bộ ở giữa đường và hiện rõ toàn thân. Trời tối, mặt đường phản sáng nhưng vệt mưa khó thấy; đạt bố cục chính S-01, chưa thể hiện ca người bất ngờ ló ra.
- Nhận xét nhãn: Mask tách người khỏi thân xe khá sát; box bus bao cả gương và bánh, không tràn sang nhà nền. Nhãn có vùng nhìn thấy: 1 person, 0 car, 1 bus.
- Cần cải thiện kịch bản: Thêm frame người vừa ló khỏi đầu hoặc đuôi xe; tăng mưa từ 42 lên 65 và so sánh khả năng nhìn người.

## 02. 097fbf54.png

![097fbf54.png](../data/class_pack/road/qc/rgb/097fbf54.png)

![nhãn 097fbf54.png](../labels_carla/overlay/097fbf54.png)

- Hiện trạng: Cây ở trái che thân xe buýt và có vẻ giao cắt với vị trí xe; người ở gần bánh phía phải. Đèn đường và mặt đường ướt rõ hơn mưa. Đạt yếu tố đêm và xe chắn ngang, bố trí cây/xe chưa tự nhiên.
- Nhận xét nhãn: Mask bus chừa phần cây; người vẫn hiện rõ, không nên suy ra bị che chỉ vì đứng trước xe. Nhãn có vùng nhìn thấy: 1 person, 0 car, 1 bus.
- Cần cải thiện kịch bản: Dời vị trí spawn bus ra khỏi cây/vỉa hè, kiểm tra va chạm; giữ một phiên bản cây che xe nhưng không xuyên vật thể.

## 03. 1351ff43.png

![1351ff43.png](../data/class_pack/road/qc/rgb/1351ff43.png)

![nhãn 1351ff43.png](../labels_carla/overlay/1351ff43.png)

- Hiện trạng: Xe buýt chắn giao lộ, người đi giữa vạch đôi; thấy nhiều cột đèn và nhà trắng phía sau. Bánh xe có vẻ nhấc khỏi mặt đường. Đúng bố cục S-01 nhưng giao thông thưa và mưa ít rõ.
- Nhận xét nhãn: Box người bám đầu đến chân; mask bus loại vùng người tiền cảnh. Chưa thấy vật thể rõ nào thuộc ba lớp bị bỏ sót. Nhãn có vùng nhìn thấy: 1 person, 0 car, 1 bus.
- Cần cải thiện kịch bản: Cho xe rơi ổn định trên mặt đường trước khi chụp; thêm xe chờ ở giao lộ và người ở các pha băng đường khác nhau.

## 04. 1ec8b76a.png

![1ec8b76a.png](../data/class_pack/road/qc/rgb/1ec8b76a.png)

![nhãn 1ec8b76a.png](../labels_carla/overlay/1ec8b76a.png)

- Hiện trạng: Thân cây ở trái che đuôi xe, người đứng gần bánh bên trái, xe con đỏ chạy ở đường phía phải. Có thêm giao thông so với các ảnh chỉ có bus/người; mưa vẫn khó quan sát.
- Nhận xét nhãn: Bus và người được tách đúng vùng; xe đỏ bên phải có box riêng sát phần nhìn thấy. Nhãn có vùng nhìn thấy: 1 person, 1 car, 1 bus.
- Cần cải thiện kịch bản: Lùi bus khỏi gốc cây và đổi yaw để xe không chắn toàn bộ giao lộ; thêm frame xe đỏ che một phần người.

## 05. 2b359456.png

![2b359456.png](../data/class_pack/road/qc/rgb/2b359456.png)

![nhãn 2b359456.png](../labels_carla/overlay/2b359456.png)

- Hiện trạng: Xe buýt rất lớn, gần sát mép trái; người ở giữa tiền cảnh, bên phải có các chậu hoa. Bánh xe trông lơ lửng, vị trí xe sát vỉa hè thiếu tự nhiên. Có người băng trước bus nhưng thiếu che khuất người.
- Nhận xét nhãn: Bus/person rõ; nhãn car #4 chỉ còn dải 77×5 px, visibility 0.012, khó nhận dạng từ RGB. Nên lọc nhãn này cho tập detection thay vì xem là xe rõ. Nhãn có vùng nhìn thấy: 1 person, 1 car, 1 bus.
- Cần cải thiện kịch bản: Kiểm tra cao độ spawn và tiếp xúc bánh; chụp sau vài giây ổn định, đổi khoảng cách camera-bus và giữ người gần vùng khuất.

## 06. 316d1bd3.png

![316d1bd3.png](../data/class_pack/road/qc/rgb/316d1bd3.png)

![nhãn 316d1bd3.png](../labels_carla/overlay/316d1bd3.png)

- Hiện trạng: Xe buýt nằm ngang đoạn đường cong, người gần bánh phía phải; nền có nhà mái đỏ và lan can. Cảnh tối với đường phản sáng, nhưng chỉ một người và không thấy xe con rõ, nên độ đa dạng S-01 còn thấp.
- Nhận xét nhãn: Mask người bám tay và chân; box bus giữ cả gương. Không gán thêm car cho vùng không nhìn thấy. Nhãn có vùng nhìn thấy: 1 person, 0 car, 1 bus.
- Cần cải thiện kịch bản: Đổi điểm chụp dọc đường cong và hướng người; thêm xe con cách bus một khoảng đủ để hiện trong ảnh.

## 07. 3c3a5540.png

![3c3a5540.png](../data/class_pack/road/qc/rgb/3c3a5540.png)

![nhãn 3c3a5540.png](../labels_carla/overlay/3c3a5540.png)

- Hiện trạng: Có xe con xanh đậm bị cắt ở mép trái, bus giữa đường và người phía trước bus. Đèn đỏ phản xuống mặt đường; bố cục có thêm xe nhưng người vẫn hiện toàn thân.
- Nhận xét nhãn: Car #12 bị cắt biên trái, nên giữ và ghi truncated nếu chuyển định dạng; car #7 dưới gầm bus chỉ cao 18 px, visibility 0.183, cần đánh dấu ca khó/lọc theo mục tiêu. Nhãn có vùng nhìn thấy: 1 person, 2 car, 1 bus.
- Cần cải thiện kịch bản: Tách hai mức: xe con hiện rõ và xe bị bus che; dịch camera để không chỉ thu được đầu xe ở mép trái.

## 08. 40394169.png

![40394169.png](../data/class_pack/road/qc/rgb/40394169.png)

![nhãn 40394169.png](../labels_carla/overlay/40394169.png)

- Hiện trạng: Ảnh dưới hầm/cầu có đèn trắng mạnh, người bên trái và bus gần tường phải. Mặt đường phản sáng nhưng không có bằng chứng mưa trực tiếp trong vùng mái che; chỉ đạt một phần S-01.
- Nhận xét nhãn: Person và bus khá sát; car #2 chỉ còn 38×9 px, visibility 0.031, không đủ hình dáng nhận xe. Không nhầm cột lớn bên trái thành bus. Nhãn có vùng nhìn thấy: 1 person, 1 car, 1 bus.
- Cần cải thiện kịch bản: Chuyển một phần cảnh ra cửa hầm để thấy mưa; đặt bus cách tường và bổ sung người ló ra sau cột ở các mức nhìn thấy.

## 09. 4cdef839.png

![4cdef839.png](../data/class_pack/road/qc/rgb/4cdef839.png)

![nhãn 4cdef839.png](../labels_carla/overlay/4cdef839.png)

- Hiện trạng: Bus chắn ngang trước nhà trắng, người phía phải; bánh phía phải có vẻ nổi trên đường. Trời tối nhưng nền nhà được chiếu khá sáng, không thấy dòng mưa rõ; đạt bố cục chính, chưa đạt tính tự nhiên.
- Nhận xét nhãn: Box bus bao gương và toàn phần nhìn thấy; mask người tách khỏi bánh/thân xe. Chưa thấy thiếu nhãn rõ trong ba lớp. Nhãn có vùng nhìn thấy: 1 person, 0 car, 1 bus.
- Cần cải thiện kịch bản: Kiểm tra mặt đường tại vị trí từng bánh và va chạm vỉa hè; giảm lặp nền bằng cách đổi ngã rẽ.

## 10. 506e3c94.png

![506e3c94.png](../data/class_pack/road/qc/rgb/506e3c94.png)

![nhãn 506e3c94.png](../labels_carla/overlay/506e3c94.png)

- Hiện trạng: Bus nằm ngang đường cong trong khu nhà thấp, người đi gần bánh bên trái. Xe có vẻ cao khỏi nền, phía trước ít xe; cảnh tối nhưng đường vẫn dễ nhìn. Chưa thể hiện người bị bus che.
- Nhận xét nhãn: Hai đối tượng chính có mask/box tương đối sát. Vùng bóng và cỏ không bị gán vào bus. Nhãn có vùng nhìn thấy: 1 person, 0 car, 1 bus.
- Cần cải thiện kịch bản: Chọn mặt đường phẳng hơn, kiểm tra cao độ xe; đổi người đi từ phía khuất ra thay vì luôn ở trước thân xe.

## 11. 5b7d2bfe.png

![5b7d2bfe.png](../data/class_pack/road/qc/rgb/5b7d2bfe.png)

![nhãn 5b7d2bfe.png](../labels_carla/overlay/5b7d2bfe.png)

- Hiện trạng: Bus giữa đường trước tường gạch và hàng cây; người ở nửa phải, chân hiện rõ. Nền và tư thế gần nhiều ảnh khác, đường phản sáng nhưng mưa khó nhận ra; chỉ đáp ứng phần bố cục S-01.
- Nhận xét nhãn: Mask người bám dáng đi, bus có mask riêng; chưa thấy xe con rõ để kết luận thiếu nhãn car. Nhãn có vùng nhìn thấy: 1 person, 0 car, 1 bus.
- Cần cải thiện kịch bản: Đổi blueprint người, quần áo và tốc độ; tăng mưa lên 65 ở một nhóm và giữ nhóm mưa 42 làm đối chứng.

## 12. 6274601d.png

![6274601d.png](../data/class_pack/road/qc/rgb/6274601d.png)

![nhãn 6274601d.png](../labels_carla/overlay/6274601d.png)

- Hiện trạng: Xe buýt rất gần camera trước dãy nhà cao, người ở gần bánh bên trái; cả hai dễ thấy. Độ lớn bus tăng nhưng vẫn là cùng loại người đi bộ; bánh xe có vẻ chưa tiếp đất.
- Nhận xét nhãn: Box người cao 146 px, không thuộc nhóm quá nhỏ; bus bao cả gương. Không cần lọc người chỉ vì nền phía sau là bus. Nhãn có vùng nhìn thấy: 1 person, 0 car, 1 bus.
- Cần cải thiện kịch bản: Giảm độ lặp bằng cách thay người và khoảng cách; kiểm tra tiếp đất rồi thử bus cách camera 8, 12 và 18 m.

## 13. 659549ba.png

![659549ba.png](../data/class_pack/road/qc/rgb/659549ba.png)

![nhãn 659549ba.png](../labels_carla/overlay/659549ba.png)

- Hiện trạng: Bus cạnh tường đá phải, người ở giữa, ánh đèn phản trên đường. Có một phần xe con ló sau đuôi bus bên trái; người vẫn không bị che. Cảnh gần S-01 về ánh sáng nhưng giao thông thấy được còn thưa.
- Nhận xét nhãn: Car #2 là dải 80×6 px, visibility 0.028 nên lọc khỏi detection; car #17 chỉ 23×29 px, visibility 0.265, giữ riêng như ca khó nếu nhận dạng được. Nhãn có vùng nhìn thấy: 1 person, 2 car, 1 bus.
- Cần cải thiện kịch bản: Dịch vị trí xe con để có các mức nhìn thấy 25%, 50%, 75%; không tăng mật độ mà để hầu hết xe nằm sau bus.

## 14. 6b3f55f3.png

![6b3f55f3.png](../data/class_pack/road/qc/rgb/6b3f55f3.png)

![nhãn 6b3f55f3.png](../labels_carla/overlay/6b3f55f3.png)

- Hiện trạng: Bus ngang đường và xe đỏ ở mép phải, người bên trái phần giữa bus; cột đèn ở trái. Bối cảnh đêm và giao thông rõ hơn ảnh chỉ hai đối tượng, mưa vẫn ít rõ.
- Nhận xét nhãn: Car #14 chạm biên phải, box dừng ở x=960; đánh dấu truncated khi xuất nhãn. Bus/person có mask riêng sát vùng thấy. Nhãn có vùng nhìn thấy: 1 person, 1 car, 1 bus.
- Cần cải thiện kịch bản: Đổi vị trí camera để có cả ảnh xe đỏ đầy đủ và ảnh cắt biên; thêm người phía khuất của bus.

## 15. 72f550e0.png

![72f550e0.png](../data/class_pack/road/qc/rgb/72f550e0.png)

![nhãn 72f550e0.png](../labels_carla/overlay/72f550e0.png)

- Hiện trạng: Người ở sát đầu xe phía phải, bus trước tường đá; đường sáng bởi đèn xe. Đây là vị trí có thể phát triển thành ca ló đầu xe, nhưng trong ảnh người gần như đã hiện toàn thân.
- Nhận xét nhãn: Mask người tách khỏi bánh, visibility 0.999; không coi việc đứng sát xe là occluded. Bus có box bao gương bên phải. Nhãn có vùng nhìn thấy: 1 person, 0 car, 1 bus.
- Cần cải thiện kịch bản: Chụp thêm các frame sớm hơn khi chỉ thấy đầu/vai người, rồi nối đến lúc người hiện toàn thân; tăng khác biệt mức che khuất.

## 16. 8a6f0943.png

![8a6f0943.png](../data/class_pack/road/qc/rgb/8a6f0943.png)

![nhãn 8a6f0943.png](../labels_carla/overlay/8a6f0943.png)

- Hiện trạng: Có thêm người áo xanh ở vỉa hè phải gần ghế và thùng rác, người chính cạnh đầu bus. Bổ sung đa dạng đối tượng nhưng cả hai đều hiện rõ; mưa và tình huống bất ngờ còn yếu.
- Nhận xét nhãn: Hai person #3 và #7 đều có mask/box, không bỏ sót người vỉa hè. Người #7 cao 187 px, đủ lớn; bus không tô vào ghế/thùng rác. Nhãn có vùng nhìn thấy: 2 person, 0 car, 1 bus.
- Cần cải thiện kịch bản: Cho người phụ đi ra từ sau xe và thay đổi trang phục/chiều cao; phân bố khoảng cách gần, trung bình, xa.

## 17. 8ebd5b5d.png

![8ebd5b5d.png](../data/class_pack/road/qc/rgb/8ebd5b5d.png)

![nhãn 8ebd5b5d.png](../labels_carla/overlay/8ebd5b5d.png)

- Hiện trạng: Bus trước tường gạch, người bên trái gần bánh, trời tối và đường ướt. Vẫn lặp mẫu bus/người đã gặp; bánh và bóng xe tạo cảm giác chưa tiếp đất chắc.
- Nhận xét nhãn: Box người 53×148 px bám phần nhìn thấy; mask bus không ăn sang tường nền. Chưa thấy car rõ bị thiếu. Nhãn có vùng nhìn thấy: 1 person, 0 car, 1 bus.
- Cần cải thiện kịch bản: Ổn định vật lý trước chụp; đổi bus khác và vị trí người thay vì chỉ đổi nền tường.

## 18. 96ed17c4.png

![96ed17c4.png](../data/class_pack/road/qc/rgb/96ed17c4.png)

![nhãn 96ed17c4.png](../labels_carla/overlay/96ed17c4.png)

- Hiện trạng: Bus chiếm gần hết chiều ngang, người giữa tiền cảnh; bên phải là hàng rào trắng và cây. Kích thước xe lớn nhưng người không bị che, đường phản sáng và mưa chưa rõ.
- Nhận xét nhãn: Person cao 163 px hiện rõ, box không cắt chân; bus có mask tách khỏi người và hàng rào. Nhãn có vùng nhìn thấy: 1 person, 0 car, 1 bus.
- Cần cải thiện kịch bản: Lùi bus để thấy thêm xe nền; thay hướng băng đường và thêm frame người mới ló khỏi đuôi xe.

## 19. 9aa52ae6.png

![9aa52ae6.png](../data/class_pack/road/qc/rgb/9aa52ae6.png)

![nhãn 9aa52ae6.png](../labels_carla/overlay/9aa52ae6.png)

- Hiện trạng: Bus ngang giao lộ có đèn đỏ và dãy nhà đỏ; người nhìn ngang tạo dáng khá hẹp. Đường ướt phản đèn rõ hơn nhiều cảnh khác nhưng vẫn thiếu mưa thấy được và giao thông đông.
- Nhận xét nhãn: Box person chỉ rộng 27 px nhưng cao 126 px, phù hợp dáng nghiêng, không phải lỗi box quá hẹp tự thân. Giữ nhãn vì người vẫn nhận ra. Nhãn có vùng nhìn thấy: 1 person, 0 car, 1 bus.
- Cần cải thiện kịch bản: Đổi hướng người cả hai chiều và các góc xiên; tăng số xe thực sự lọt vào camera ở giao lộ.

## 20. a126bc19.png

![a126bc19.png](../data/class_pack/road/qc/rgb/a126bc19.png)

![nhãn a126bc19.png](../labels_carla/overlay/a126bc19.png)

- Hiện trạng: Bus đặt dưới cầu trên cao, cột trụ sát đầu xe phải; người gần bánh phía phải. Có đường ướt nhưng dưới mái cầu khó kiểm tra mưa; vị trí bus sát trụ thiếu khoảng trống.
- Nhận xét nhãn: Box bus bao vùng thấy, không tô cột; người có mask riêng và toàn thân rõ. Không suy ra nhãn thiếu chỉ từ vùng sau trụ. Nhãn có vùng nhìn thấy: 1 person, 0 car, 1 bus.
- Cần cải thiện kịch bản: Dời bus cách trụ, kiểm tra collision; chụp cả trong và ngoài vùng mái cầu để so sánh phản sáng/mưa.

## 21. a3cc7d29.png

![a3cc7d29.png](../data/class_pack/road/qc/rgb/a3cc7d29.png)

![nhãn a3cc7d29.png](../labels_carla/overlay/a3cc7d29.png)

- Hiện trạng: Có xe con ló ở bên trái bus và người băng phía trước; hậu cảnh là cầu và đèn tín hiệu. Cảnh có che khuất xe thật sự nhưng người vẫn hiện rõ, còn cảm giác bus nổi khỏi mặt đường.
- Nhận xét nhãn: Car #4 có 58% pixel nhìn thấy, giữ làm ca che khuất; car #2 chỉ 6×2 px và visibility 0.001, nên lọc. Không kéo box car #4 xuyên vào thân bus. Nhãn có vùng nhìn thấy: 1 person, 2 car, 1 bus.
- Cần cải thiện kịch bản: Giữ xe con bị che vừa phải, thêm người ló sau bus; sửa cao độ và kiểm tra va chạm trước xuất ảnh.

## 22. aa16401a.png

![aa16401a.png](../data/class_pack/road/qc/rgb/aa16401a.png)

![nhãn aa16401a.png](../labels_carla/overlay/aa16401a.png)

- Hiện trạng: Cột hầm lớn bên trái che đuôi bus; người phía phải hiện rõ dưới đèn trắng. Mái hầm làm thời tiết mưa không quan sát trực tiếp được. Đây là che khuất bus bởi cột, chưa phải người khuất sau bus.
- Nhận xét nhãn: Mask bus chừa đúng vùng cột, box vẫn bao khoảng giữa các phần nhìn thấy; visibility bus 0.862 phù hợp có che. Person hiện đầy đủ. Nhãn có vùng nhìn thấy: 1 person, 0 car, 1 bus.
- Cần cải thiện kịch bản: Tách ca cột che bus và ca bus che người; dịch đường đi người tới góc khuất, thêm ảnh ngoài cửa hầm.

## 23. b5167bd2.png

![b5167bd2.png](../data/class_pack/road/qc/rgb/b5167bd2.png)

![nhãn b5167bd2.png](../labels_carla/overlay/b5167bd2.png)

- Hiện trạng: Bus trước cửa nhà màu xanh dưới cầu, người ở giữa đường; có ghế và cây ở trái. Cảnh sáng do đèn, bánh xe có vẻ lơ lửng. Bố cục bus/person đúng nhưng nền dưới cầu lặp và thiếu xe khác thấy được.
- Nhận xét nhãn: Box và mask bus/person khá sát; khoảng rỗng dưới gầm không nên được coi là thân xe. Chưa thấy đối tượng lớn rõ bị bỏ nhãn. Nhãn có vùng nhìn thấy: 1 person, 0 car, 1 bus.
- Cần cải thiện kịch bản: Kiểm tra vị trí bánh với mặt đường; chuyển một phần cảnh sang phố thoáng và bổ sung xe con trước camera.

## 24. ba18d40f.png

![ba18d40f.png](../data/class_pack/road/qc/rgb/ba18d40f.png)

![nhãn ba18d40f.png](../labels_carla/overlay/ba18d40f.png)

- Hiện trạng: Trụ cầu lớn che giữa thân bus, người đứng trước mặt trụ rất tối nên khó thấy trên RGB. Đường ướt và ánh đèn hầm rõ; ảnh hữu ích cho thiếu sáng nhưng không thể hiện mưa trực tiếp.
- Nhận xét nhãn: Bus visibility 0.66 vì trụ che; person visibility 1.0 dù tối, cho thấy visibility đo che khuất, không đo độ sáng. Giữ ca tối và rà mask người bằng ảnh gốc. Nhãn có vùng nhìn thấy: 1 person, 0 car, 1 bus.
- Cần cải thiện kịch bản: Giữ một số ca tối như ảnh này, thêm các mức đèn khác; không chỉ tăng visibility mà phải đánh giá độ tương phản của người với nền.

## 25. cac46a37.png

![cac46a37.png](../data/class_pack/road/qc/rgb/cac46a37.png)

![nhãn cac46a37.png](../labels_carla/overlay/cac46a37.png)

- Hiện trạng: Người đi trên vạch sang đường, bus ngang giao lộ và xe đỏ ló ở bên phải. Ảnh tối hơn nhiều ảnh khác, có phản sáng và đèn đỏ, gần ca đêm S-01 nhưng người vẫn hiện toàn thân.
- Nhận xét nhãn: Car #6 có box 57×36 px, visibility 0.457, giữ như xe che một phần; car #2 chỉ 3×3 px/7 pixel nhìn thấy, nên lọc. Person tối nhưng mask vẫn tách rõ. Nhãn có vùng nhìn thấy: 1 person, 2 car, 1 bus.
- Cần cải thiện kịch bản: Giữ thêm cảnh có vạch sang đường, thay mức mưa và chiếu sáng; chụp người trước/sau khi rời vùng khuất của bus.

## 26. d5f2d73a.png

![d5f2d73a.png](../data/class_pack/road/qc/rgb/d5f2d73a.png)

![nhãn d5f2d73a.png](../labels_carla/overlay/d5f2d73a.png)

- Hiện trạng: Bus ở dưới cầu, người gần giữa đường; nền bên trái mở sâu và có xe rất xa. Mưa không rõ dưới mái, bus có cảm giác chưa tiếp đất; ca chính hiện quá dễ so với tình huống bất ngờ.
- Nhận xét nhãn: Car #4 visibility 1.0 nhưng chỉ 9×4 px, nên lọc vì quá nhỏ dù không bị che. Bus/person lớn có box và mask phù hợp. Nhãn có vùng nhìn thấy: 1 person, 1 car, 1 bus.
- Cần cải thiện kịch bản: Không dùng visibility đơn độc để lọc; đặt xe xa gần hơn và thêm người che khuất, kiểm tra vật lý của bus.

## 27. dc597ecd.png

![dc597ecd.png](../data/class_pack/road/qc/rgb/dc597ecd.png)

![nhãn dc597ecd.png](../labels_carla/overlay/dc597ecd.png)

- Hiện trạng: Đường hẹp giữa vách lớn trái và tường phải, bus bị vách che bên trái; người ở vùng tối gần bánh trái. Có đường ướt nhưng mưa khó thấy; bố cục khó hơn do thiếu sáng và vật cản nền.
- Nhận xét nhãn: Bus visibility 0.797 và mask chừa vách. Person 29×131 px hiện rất tối nhưng visibility 1.0; cần phân biệt thiếu sáng với bị che. Nhãn có vùng nhìn thấy: 1 person, 0 car, 1 bus.
- Cần cải thiện kịch bản: Thêm các mức ánh đèn và vị trí camera để đánh giá người sát nền tối; đổi lộ trình người để thực sự có pha ló khỏi bus.

## 28. e04b23dc.png

![e04b23dc.png](../data/class_pack/road/qc/rgb/e04b23dc.png)

![nhãn e04b23dc.png](../labels_carla/overlay/e04b23dc.png)

- Hiện trạng: Người chính gần đầu bus phía phải, thêm người áo kẻ ở vỉa hè xa hơn. Đường trước nhà cao tương đối vắng và phản sáng; có đa dạng vị trí nhưng hai người đều gần như hiện hết.
- Nhận xét nhãn: Cả person #3 và #29 đều có nhãn; #29 chỉ cao 92 px nhưng đủ nhận ra, giữ. Bus box gồm gương, không nhập người đứng cạnh vào lớp bus. Nhãn có vùng nhìn thấy: 2 person, 0 car, 1 bus.
- Cần cải thiện kịch bản: Cho người phụ tiến/lùi để tạo kích thước khác nhau; thêm ca che một phần và thay hướng băng đường của người chính.

## 29. e2d4c819.png

![e2d4c819.png](../data/class_pack/road/qc/rgb/e2d4c819.png)

![nhãn e2d4c819.png](../labels_carla/overlay/e2d4c819.png)

- Hiện trạng: Người đi trước bánh trái, bus ngang giao lộ với đèn tín hiệu và cây xa. Ảnh có độ nhòe nhẹ ở người/bánh nên biên khó hơn; vẫn thiếu người khuất sau bus và mưa rõ.
- Nhận xét nhãn: Box người bao dáng đi, mask cần hiểu theo biên vật thể thay vì toàn vùng nhòe. Không thấy thêm car lớn rõ để khẳng định thiếu nhãn. Nhãn có vùng nhìn thấy: 1 person, 0 car, 1 bus.
- Cần cải thiện kịch bản: Thay tốc độ người và thời điểm chụp để có cả ảnh nét/nhòe có kiểm soát; thêm chuỗi người ló ra trước đầu xe.

## 30. f49a4e3a.png

![f49a4e3a.png](../data/class_pack/road/qc/rgb/f49a4e3a.png)

![nhãn f49a4e3a.png](../labels_carla/overlay/f49a4e3a.png)

- Hiện trạng: Bus ở sát tường đá phải, người trước đầu xe; đèn chiếu tường rất sáng và xe khác chỉ ló dưới đuôi bus. Đạt đêm/đường ướt, nhưng ánh sáng lệch mạnh và người không bị che.
- Nhận xét nhãn: Car #2 chỉ còn dải 81×11 px, visibility 0.094, nên lọc khỏi detection hoặc giữ riêng để phân tích che khuất nặng. Box person/bus bám vùng thấy. Nhãn có vùng nhìn thấy: 1 person, 1 car, 1 bus.
- Cần cải thiện kịch bản: Dời bus khỏi tường, giảm vùng sáng gắt; đưa xe con ra khỏi phía sau bus và thêm pha người mới xuất hiện.

## Tổng kết cả lô

- 3 vấn đề lặp lại nhiều nhất:
  1. Xe buýt thường có vẻ nhấc bánh khỏi mặt đường hoặc nằm quá sát cây, cột, tường. Ví dụ `2b359456.png` có bánh lơ lửng; `097fbf54.png` có cây giao cắt vị trí xe; `ba18d40f.png` có trụ che giữa thân bus. Cần kiểm tra spawn, collision và ổn định vật lý; ảnh đơn lẻ chưa đủ xác định nguyên nhân trong mã mô phỏng.
  2. Cùng bus trắng/xanh và người chính mặc đồ tương tự lặp lại. Trong 30 ảnh, người #3 có visibility từ 0.999 đến 1.0, nên thiếu chính ca người bị bus che rồi bất ngờ xuất hiện. Chỉ `8a6f0943.png` và `e04b23dc.png` có thêm người có vùng nhìn thấy trong nhãn. Nền thay đổi nhưng tình huống tương tác chưa đa dạng.
  3. Trời tối và đường phản sáng khá rõ, nhưng hạt/vệt mưa khó quan sát; nhiều cảnh ở dưới cầu/hầm. Một số xe có nhãn nhưng chỉ còn vài pixel hoặc dải mỏng dưới bus. Số xe/người thấy trong ảnh không chứng minh mô phỏng thiếu tổng số actor, vì mật độ yêu cầu là tối đa trên bản đồ, không phải tất cả phải lọt camera.
- Tình huống còn thiếu: người chỉ lộ đầu/vai/chân sau bus; trẻ em và người có chiều cao/trang phục khác; hướng băng đường hai chiều; mưa nặng thấy rõ; sương mù/ngược sáng; giao thông Việt Nam đông; xe con có các mức che vừa phải và người ở nhiều khoảng cách. Các ca này được bổ sung bằng ảnh AI theo G1–G5, nhưng ảnh AI vẫn cần kiểm tra hình học và gán nhãn riêng.
- Đề xuất kịch bản cho lần chạy sau: sửa vị trí spawn, chờ vật lý ổn định và kiểm tra ảnh bánh chạm đường trước. Giữ một nhóm S-01 gốc để đối chứng; thử riêng mưa 42/65/85, mặt trời −4°/−8°/−12°, camera-bus 8/12/18 m. Cho người đi từ vùng khuất qua các mức nhìn thấy khoảng 25%/50%/75%/100%; thay blueprint, hướng và tốc độ. Chọn cả cảnh ngoài trời và cửa hầm, thêm xe/người thật sự lọt camera; đổi từng nhóm tham số để còn so sánh nguyên nhân.

Đối với tập detection, đề xuất lọc box có một cạnh dưới khoảng 20 px hoặc chỉ vài pixel nhìn thấy, đồng thời giữ nhãn gốc để truy vết. Không tự xoá mask/nhãn gốc của bài review. Không lọc một người chỉ vì tối hoặc dáng nghiêng; cần xét cả khả năng nhận ra và mục tiêu dữ liệu. Chi tiết nhãn nhìn thấy được ghi trong [carla_label_audit.csv](carla_label_audit.csv).
