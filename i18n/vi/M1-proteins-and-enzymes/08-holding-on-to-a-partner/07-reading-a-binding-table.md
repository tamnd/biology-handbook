---
title: Đọc một bảng số liệu về sự gắn
source: content/M1-proteins-and-enzymes/08-holding-on-to-a-partner/07-reading-a-binding-table.md
source_hash: "5d89e239"
translator: agent:m1-ch08
reviewed_by: ""
---

Vi khuẩn có một protein với cái tên ngắn MnmG. Nó tác động lên những phân tử RNA nhỏ, và chỉ làm được khi đang giữ một kẻ trợ giúp màu vàng, FAD, thứ mà tế bào làm từ một vitamin. MnmG giữ FAD chặt đến đâu? Năm 2025, Laila Maes và các cộng sự đã đo điều này, và mọi số đọc đều được công khai [@maes2025; @maresmejia2025]. Vậy bạn có thể tự tìm ra con số.

## Một ánh sáng yếu dần

FAD phát sáng xanh lục khi ánh sáng xanh lam rọi vào. Trong túi của MnmG, nó sáng yếu hơn. Vậy ánh sáng cho biết bao nhiêu FAD đã được gắn, như màu sắc đã làm với myoglobin. Mỗi ống chứa \qty{5}{µmol/L} FAD ở \qty{25}{°C} và pH 7,5, và lượng MnmG tăng từ ống này sang ống khác. Trong ống còn có protein MnmE, bạn ghép của MnmG. Các tác giả làm cả hàng ống ba lần. Dưới đây là trung bình của ba lần. Hai hàng nữa, ở 0,345 và 0,69, chỉ có trong thư mục dữ liệu.

| MnmG toàn phần (\unit{µmol/L}) | Ánh sáng (đơn vị của máy) |
| --- | --- |
| 0,17 | 75,35 |
| 1,38 | 73,80 |
| 2,76 | 71,59 |
| 5,52 | 67,20 |
| 11,0 | 59,15 |
| 15,8 | 54,22 |
| 22,6 | 49,21 |
| 33,1 | 44,79 |
| 51,2 | 41,00 |
| 76,8 | 39,81 |
| 111 | 40,23 |
| 167 | 40,40 |

Ánh sáng giảm từ khoảng 75 xuống khoảng 40 rồi đứng lại đó. Vậy bạn biết cả hai đầu, và điểm nửa nằm ở chỗ ánh sáng đi được nửa đường xuống.

::: lab lab:m1-08-read-a-curve (Đọc một hằng số phân li từ một bảng) {kind=data data=fad-binding minutes=50}
*Câu hỏi.* Hằng số phân li của MnmG và FAD trong các điều kiện này là bao nhiêu? Và một protein có một túi có giải thích được cả bảng không?

*Tiên đoán của bạn.* Điểm nửa nằm giữa hai hàng nào? $K_\mathrm{d}$ lớn hơn hay nhỏ hơn protein toàn phần tại điểm đó?

*Cách làm.*

1. Lấy 75,35 làm ánh sáng khi mọi FAD đều tự do, và 39,81, giá trị thấp nhất, làm ánh sáng khi mọi FAD đều đã gắn. Tính ánh sáng ở đúng giữa.
2. Vẽ ánh sáng theo protein toàn phần. Dùng loại giấy mà mỗi bước sang phải là một thừa số mười, hoặc một bảng tính.
3. Đọc protein toàn phần tại điểm nửa từ hình bạn vẽ.
4. Ở đó một nửa FAD đã gắn. Trừ đi lượng protein đã gắn này, \qty{2.5}{µmol/L}, để được protein tự do. Đó là $K_\mathrm{d}$ của bạn.
5. Bây giờ hãy thử bức tranh một túi. Với $K_\mathrm{d}$ của bạn, dùng phương trình đúng tính tỉ phần phải được gắn ở 2,76 và ở \qty{33.1}{µmol/L} protein toàn phần. Đổi cả hai ra ánh sáng và so với bảng.
6. Mở bảng đầy đủ trong thư mục dữ liệu, lấy lần lượt từng cột trong ba cột số đọc, và tìm ba điểm nửa. Chúng cách nhau bao xa?

*Điều gì có thể sai.* Một phần protein có thể không hoạt động. Hai đầu của đường cong đến từ những hàng đơn lẻ. Và công thức chỉ đúng cho một loại túi không thay đổi khi các protein khác đến gần.

*Tiếp theo.* Thư mục dữ liệu còn ba bộ nữa. Hãy tính bộ B ở @exr:m1-08-set-b.
:::

## Điều chúng ta tìm thấy, và điều bài báo nói

@fig:m1-08-read-a-curve cho thấy các điểm của bảng. Ánh sáng ở giữa là $(75.35 + 39.81)/2 = 57.58$, và hình vẽ cho protein toàn phần khoảng \qty{12.4}{µmol/L}. Trừ 2,5, và hằng số khoảng \qty{10}{µmol/L}. Khớp phương trình đúng bằng máy tính cho 10,5 ± 1,4.

::: figure fig:m1-08-read-a-curve {fig=m1-08-read-a-curve width=1 alt="Ánh sáng, 35 đến 80, theo MnmG toàn phần, 0,1 đến 200 micromol trong một lít trên một trục theo bậc mười. Mười bốn chấm nằm gần 75, giảm trong khoảng 3 đến 40, và kết thúc gần 40. Một đường đứt nét ở 57,6 gặp chúng ở 12,4. Một đường cong cho một túi đi qua cùng điểm nửa nhưng giảm thoai thoải hơn."}
Ánh sáng của FAD khi thêm MnmG, từ dữ liệu của Mares-Mejía và các cộng sự [@maresmejia2025]. Các chấm là trung bình của ba số đọc, và các vạch đi từ số thấp nhất đến số cao nhất. Đường cong được tính cho một túi với \qty{10}{µmol/L}. Nó không phải là một phép khớp.
:::

Bài báo đưa ra 14 ± 2 cho bộ này. Nếu dùng công thức ngắn với protein toàn phần, ta được 13,7, gần với giá trị đã in. Bài báo nói rằng họ dùng phương trình đúng, và ta không biết được bước nào tạo ra khác biệt. Thứ tự của bốn bộ thì vẫn thế. Nhưng không có dữ liệu mở thì chẳng ai hỏi được.

Một túi có giải thích được bảng này không? Ở bên trái hình, các chấm nằm trên đường cong, nên lượng gắn ít hơn điều một túi tiên đoán. Ở bên phải, lượng gắn nhiều hơn.

::: example ex:m1-08-too-steep (Dốc hơn một túi)
Các điểm đi từ 10 đến 90 phần trăm đã gắn nhanh đến đâu? Ánh sáng giảm tất cả là $75.35 - 39.81 = 35.54$.

*Trong bảng.* Mười phần trăm ứng với ánh sáng $75.35 - 3.55 = 71.8$, gần hàng 2,76, và hình vẽ đặt nó ở khoảng \qty{2.6}{µmol/L}. Chín mươi phần trăm là $39.81 + 3.55 = 43.36$, nằm gần \qty{39}{µmol/L}. Tỉ số là $39/2.6 = 15$.

*Với một túi* có hằng số 10 và 5 FAD, hãy lấy tự do cộng đã gắn. Ở 10 phần trăm, tổng là $10/9 + 0.5 = 1.61$. Ở 90 phần trăm, nó là $90 + 4.5 = 94.5$. Tỉ số là $94.5/1.61 = 59$.
:::

Vậy điểm nửa được đo tốt, còn bức tranh đơn giản đằng sau nó thì chưa đủ. Có một thứ khác thay đổi khi protein tăng. MnmG làm việc theo cặp, và cùng MnmE nó tạo thành những nhóm bốn hoặc sáu [@maes2025], nên một phỏng đoán tốt là các nhóm ấy dễ hình thành hơn ở nồng độ cao và giữ FAD tốt hơn. Bảng này không trả lời được. Một con số có sai số nhỏ vẫn có thể dựa trên một mô hình quá đơn giản. Vậy hãy luôn vẽ các điểm ra.

## Các đối chứng bị thiếu thường xuyên đến đâu?

Inga Jarmoskaite và các cộng sự đọc 100 nghiên cứu có đưa ra hằng số phân li của protein với RNA [@jarmoskaite2020]. Trong đó, 70 nghiên cứu không nói rằng họ đã thay đổi thời gian chờ, và chỉ 5 nghiên cứu đã thay đổi lượng của bạn ghép được theo dõi. Thiếu một đối chứng không có nghĩa là con số sai. Nhưng một sai số nhỏ được in ra không cho thấy con số ấy an toàn.

Các tác giả cũng nêu một cặp cần hơn 100 giờ mới tới cân bằng. Bị đọc quá sớm, nó đã trông yếu hơn thực tế một nghìn lần. Vậy khi đọc một $K_\mathrm{d}$, hãy hỏi bốn điều: ở nhiệt độ và pH nào, sau bao lâu, với bao nhiêu bạn ghép được theo dõi, và các điểm đâu?

::: check chk:m1-08-both-ends
Giả sử các tác giả đã dừng ở \qty{11}{µmol/L} MnmG. Khi ấy vì sao bạn không thể đọc $K_\mathrm{d}$ từ bảng?
:::

::: check chk:m1-08-waiting
Một bài báo cho $K_\mathrm{d} = \qty{5}{pmol/L}$ và nói rằng mỗi ống đã đứng mười phút. Bạn cần thêm con số nào để đánh giá điều này? Một sai sót sẽ lệch về phía nào?
:::
