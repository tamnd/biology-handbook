---
title: Chu kì hai năm và hỗn loạn
source: content/F5-mathematical-models-in-biology/02-discrete-steps/06-two-year-cycles-and-chaos.md
source_hash: "3b673af4"
translator: agent:f5-ch02
reviewed_by: ""
---

*Erophila verna* là một loài cây nhỏ có hoa trắng, sống chưa đến một năm. Ewa Symonides và cộng sự đã đếm nó ngoài đồng trong bảy năm. Các con số chạy theo chu kì hai năm: nhiều, ít, nhiều, ít. Các tác giả quy điều này cho sự đông đúc: sau một năm đầy là một năm thưa [@symonides1986].

Quy tắc đông đúc cũng làm như vậy. Với $\lambda = 3.3$, mạng nhện của @fig:f5-02-cobweb-repels kết thúc trên một khung kín. Hãy kiểm tra bằng máy tính bỏ túi: $688 + 2.3 \times 688 \times 0.312 = 1182$, và $1182 - 2.3 \times 1182 \times 0.182 = 687$. Không có thời tiết nào tạo ra chu kì này. Sự đông đúc của năm này tạo ra sự thưa vắng của năm sau.

## Vặn một cái núm

Hãy nâng $\lambda$ lên nữa và nhìn các con số sau một lần chạy dài (@fig:f5-02-route-to-chaos).

- Đến $\lambda = 3$, con số lắng xuống ở $K$.
- Từ 3 đến khoảng 3,45 nó chạy theo chu kì hai năm.
- Rồi đến chu kì bốn năm, ở $\lambda = 3.5$ với các giá trị 1 225, 536, 1 158 và 701. Các chu kì tám năm, mười sáu năm và dài hơn đến sau những bước ngày càng nhỏ của $\lambda$.
- Ở khoảng 3,57 việc nhân đôi đi tới chỗ kết thúc [@may1976]. Với phần lớn các giá trị trên mức đó mà bạn thử, các con số không bao giờ lặp lại. Xen giữa chúng là những cửa sổ hẹp lại có chu kì.

::: figure fig:f5-02-route-to-chaos {fig=f5-02-route-to-chaos width=1 alt="Bốn đồ thị của số cây theo 30 năm. Phần a, hệ số 2,6: các chấm leo từ 100 và lắng xuống ở 1 000. Phần b, hệ số 3,3: chúng nhảy giữa hai giá trị. Phần c, hệ số 3,5: chúng lặp lại bốn giá trị. Phần d, hệ số 3,9: chúng nhảy giữa khoảng 130 và 1 310 mà không có khuôn mẫu nào lặp lại."}
Một quy tắc, bốn giá trị của $\lambda$, mỗi lần từ 100 cây với $K = 1000$. Mỗi chấm là một năm của mô hình. Các đường mảnh chỉ để dẫn mắt.
:::

## Hai điểm xuất phát, cách nhau một cây

Hãy lấy $\lambda = 3.9$ và chạy hai lần, một lần từ 500 cây và một lần từ 501. Bảng cho các con số của cả hai lần chạy, làm tròn đến số cây nguyên.

| Năm | 0 | 2 | 4 | 6 | 8 | 9 | 10 | 11 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Lần chạy thứ nhất | 500 | 426 | 692 | 132 | 1 185 | 550 | 1 268 | 283 |
| Lần chạy thứ hai | 501 | 422 | 704 | 138 | 1 209 | 478 | 1 201 | 500 |

Trong tám năm hai lần chạy trông như một. Đến năm 11 một bãi cỏ thưa còn bãi kia thì không. Khoảng lệch một cây đã lớn thành hơn 200. Không ai gieo xúc xắc, và cùng một điểm xuất phát cho cùng một lần chạy mỗi lần.

::: definition def:f5-02-deterministic-chaos (Hỗn loạn tất định) {lean="none: a description for this book; the volume of Mathematics 3.0 on dynamical systems gives an exact one"}
**Hỗn loạn tất định** là một cách vận động của một quy tắc không chứa ngẫu nhiên. Các con số của nó ở trong những giới hạn, không bao giờ lắng vào một chu kì, và tách xa nhau từ hai điểm xuất phát gần nhau bao nhiêu tuỳ ý.
:::

*Tất định* nghĩa là trạng thái bây giờ ấn định trạng thái kế tiếp. *Trong những giới hạn* loại ra kiểu tăng trưởng thông thường, nơi hai điểm xuất phát cũng tách xa nhau. Math 3.0, Tập N10, xét họ quy tắc này với các chứng minh.

Không số đếm nào là chính xác tuyệt đối. Với $\lambda = 3.9$, một sai số nhỏ trung bình lớn lên theo hệ số khoảng 1,6 mỗi năm. Nếu bạn đếm tốt hơn mười lần, bạn được thêm khoảng năm năm dự báo. May rút ra hai bài học từ đây. Một dãy số đếm trông hoang dại không nhất thiết đến từ thời tiết hoang dại hay đếm kém. Và ngay cả khi biết chính xác một quy tắc, việc dự báo cho một năm xa có thể là không làm được [@may1976].

## Ngoài kia có thật không?

Các quần thể có làm như vậy không? Bài báo của May có một đồ thị về 28 quần thể côn trùng. 24 quần thể từ thực địa có xu hướng nằm ở nơi quần thể lắng xuống, còn 4 quần thể từ phòng thí nghiệm có xu hướng dao động hoặc tệ hơn [@may1976]. Một nghiên cứu về sau lấy 172 dãy số đếm từ thiên nhiên. Nghiên cứu ấy tìm thấy bằng chứng của hỗn loạn ở hơn 30 phần trăm, nhiều nhất ở sinh vật phù du và côn trùng, ít nhất ở chim và thú. Với các mô hình một con số như của chúng ta, nó tìm thấy hỗn loạn ở dưới 10 phần trăm [@rogers2022]. Vậy câu trả lời phụ thuộc vào loài và cả vào công cụ.

::: lab lab:f5-02-cobweb-by-hand (Hai mạng nhện với máy tính bỏ túi) {kind=activity kit=kitchen hazard=0 minutes=60 days=1 replicates=2 people=none control="cùng hai điểm xuất phát đó với hệ số tăng 2,6, khi khoảng lệch phải co lại"}
*Câu hỏi.* Sau bao nhiêu năm thì hai lần chạy từ 500 và 501 cây lệch nhau hơn 100?

*Dự đoán của bạn.* Hãy ghi số năm mà bạn chờ đợi cho $\lambda = 2.6$ và cho $\lambda = 3.8$, hoặc "không bao giờ".

*Bạn cần.* Bộ dụng cụ 0, nhà bếp: một máy tính bỏ túi, giấy kẻ ô vuông, một cái thước và hai cây bút chì.

*Các bước.*

1. Cho $K = 1000$. Tính số cây năm sau với $\lambda = 3.8$ từ 0, 200, 400, 600, 800, 1 000, 1 200 và 1 357 cây. Vẽ đường cong và đường chéo.
2. Đi mười bước trên mạng nhện từ 500, chỉ dùng thước. Đọc các con số từ trục.
3. Bây giờ tính 15 bước từ 500 bằng máy tính. Giữ mọi chữ số. Làm lại như thế từ 501.
4. Ghi khoảng lệch giữa hai lần chạy của mỗi năm vào cột thứ ba.
5. *Đối chứng.* Làm lại bước 3 và 4 với $\lambda = 2.6$.

*Từ số đến đồ thị.* Vẽ độ lớn của khoảng lệch theo năm cho cả hai $\lambda$. Đánh dấu năm đầu tiên có khoảng lệch trên 100. Trong lần chạy của chúng tôi với $\lambda = 3.8$ đó là năm 14.

*Cái gì có thể sai.* Cái thước gây một sai số nhỏ ở mỗi bước, và với $\lambda = 3.8$ mạng nhện phóng to nó lên. Đến năm nào thì bước 2 rời khỏi bước 3?
:::

::: check chk:f5-02-chaos-or-chance
Hai sinh viên chạy cùng một quy tắc từ 500 cây và được hai con số khác nhau ở năm 40. Một người nói rằng trong hỗn loạn có ngẫu nhiên. Còn điều gì khác có thể giải thích sự khác nhau?
:::
