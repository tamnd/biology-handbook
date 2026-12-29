---
title: Dựng lại một cây hướng dương năm 1919
source: content/F5-mathematical-models-in-biology/16-a-model-that-others-can-run/02-rebuild-a-sunflower-of-1919.md
source_hash: "a9ab1fbc"
translator: agent:f5-ch16
reviewed_by: ""
---

Vào một tháng Năm, hơn một trăm năm trước, những cây hướng dương non đứng trên một cánh đồng ở Riverside, bang California. H. S. Reed và R. H. Holland chấm một vạch mực lên mỗi thân cây, cách ngọn 10 xentimét về phía dưới. Rồi cứ bảy ngày họ trở lại một lần, cho đến tháng Tám, và đo từ vạch đến ngọn. Họ in ra chiều cao trung bình của 58 cây vào từng ngày trong mười hai ngày đo, đến ngày 84 [@reed1919]. @fig:f5-16-plants-to-scale cho thấy cây trung bình ấy lớn lên.

::: figure fig:f5-16-plants-to-scale {fig=f5-16-plants-to-scale width=1 alt="Bảy hình vẽ một cây hướng dương đứng cạnh nhau bên một thước chia theo xentimét, bên trái là một người cao 170 xentimét. Chiều cao tính từ vạch mực là 18 xentimét vào ngày 7, 68 vào ngày 21, 131 vào ngày 35, 206 vào ngày 49, 247 vào ngày 63, 254 vào ngày 77 và 254,5 vào ngày 84. Ba cây cuối mang một đầu hoa."}
Trung bình của 58 cây hướng dương [@reed1919]. Chiều cao tính từ vạch mực được vẽ đúng tỉ lệ. Lá và hoa thì vẽ theo dáng của cây hướng dương, không theo bài báo.
:::

Cây lúc đầu lớn chậm, rồi nhanh, rồi lại chậm. Trong tuần sau ngày 35, cây trung bình cao thêm 38,5 xentimét, còn trong tuần cuối là 0,7. Reed và Holland đặt một đường cong hình chữ S lên các con số. Bạn đã biết loại đường này từ Chương 4, Giới hạn của tăng trưởng. Trong [[logistic-equation|phương trình logistic]], mức tăng lúc đầu tỉ lệ với kích thước, rồi tắt dần khi đến gần một giới hạn.

Không có tệp nào, và hai tác giả thì không ai hỏi được nữa. Bạn có dựng lại được đường cong của họ không?

## Đọc các phần

Họ viết đường cong theo lối của thời mình, với lôgarit thập phân. Viết bằng các chữ của chương này, dòng của họ là
$$ \log_{10} \frac{h}{H - h} = K \, (t - t_{1/2}). $$ {#eq:f5-16-paper-line}
Ở đây $h$ là chiều cao trung bình tính từ vạch, và $t$ là thời gian từ khi các cây được đánh dấu. Bài báo cho ba hằng số. $H = \qty{254.5}{cm}$ là chiều cao cuối cùng. $t_{1/2} = \qty{34.2}{d}$ là ngày cây đạt một nửa chiều cao ấy. $K = \qty{0.0421}{d^{-1}}$ nói đường cong dốc đến đâu.

Bạn muốn $h$ đứng ở bên trái. Hãy đổi lôgarit thành luỹ thừa của mười, $h/(H-h) = 10^{K(t - t_{1/2})}$, rồi lật ngược cả hai vế: $H/h - 1 = 10^{-K(t - t_{1/2})}$. Cộng 1, và giải ra $h$:
$$ h(t) = \frac{H}{1 + 10^{-K (t - t_{1/2})}}. $$ {#eq:f5-16-paper-curve}

Hãy thử nó trước khi dùng. Vào ngày $t_{1/2}$, luỹ thừa là $10^0 = 1$, và $h = H/2$. Rất lâu sau đó luỹ thừa gần bằng 0, và $h$ đến sát $H$. Cả hai đều đúng như phải thế.

::: example ex:f5-16-day-seven (Hàng đầu tiên, tính tay)
Vào ngày 7, số mũ là $-0.0421 \times (7 - 34.2) = 1.1451$, và $10^{1.1451} = 13.97$. Vậy $h = \qty{254.5}{cm}/(1 + 13.97) = \qty{17.0}{cm}$. Bài báo in 17,05. Cây trung bình đo được 17,93.
:::

Hãy tính thêm ba hàng của @tbl:f5-16-rebuild bằng máy tính bỏ túi trước khi nhìn cột thứ ba.

| Ngày | Đo được, cm | Dựng lại, cm | In năm 1919, cm |
| --- | --- | --- | --- |
| 7 | 17,93 | 17,00 | 17,05 |
| 14 | 36,36 | 31,47 | 31,43 |
| 21 | 67,76 | 55,38 | 55,35 |
| 28 | 98,10 | 90,12 | 90,09 |
| 35 | 131,00 | 132,18 | 132,21 |
| 42 | 169,50 | 173,19 | 173,06 |
| 49 | 205,50 | 205,54 | 205,64 |
| 56 | 228,30 | 227,06 | 227,01 |
| 63 | 247,10 | 239,80 | 239,74 |
| 70 | 250,50 | 246,82 | 246,87 |
| 77 | 253,80 | 250,55 | 250,56 |
| 84 | 254,50 | 252,48 | 252,46 |

: Đường cong năm 1919, chạy lại. Cột thứ hai và cột cuối được in trong bài báo [@reed1919]. Cột thứ ba tính từ @eq:f5-16-paper-curve. {#tbl:f5-16-rebuild}

Mười hai chiều cao, và chỗ khác nhau lớn nhất giữa hai cột cuối là 0,13 xentimét. Các tác giả lấy giá trị từ những bảng số in sẵn, và ở đó các chữ số cuối bị mất. **Đường cong năm 1919 chạy được.** Chỉ cần một phương trình, ba hằng số có đơn vị và một bảng để so.

## Làm thế nào với một bài báo bất kì

@fig:f5-16-rebuild-strip cho thấy con đường bạn vừa đi, dùng được cho mọi bài báo.

::: mechanism mech:f5-16-rebuild (Từ trang in đến cùng một đường cong)
1. Đọc các phần. Đánh dấu trong bài báo từng phương trình, từng tham số cùng đơn vị, từng giá trị ban đầu, và một hình hay một bảng mà bạn muốn có lại.
2. Chép chúng lên một tờ giấy của bạn. Để một ô trống cho mỗi thứ bạn không tìm thấy. Các ô trống là danh sách câu hỏi của bạn.
3. Chạy mô hình. Bắt đầu bằng một hàng tính tay, để bạn biết một con số đúng trông ra sao.
4. Đặt đường cong của bạn chồng lên đường đã in. Khi có con số, hãy so con số chứ đừng chỉ so hình dáng.
5. Nếu chúng khác nhau, hãy tìm điểm *đầu tiên* mà chúng tách ra. Lệch ngay lúc đầu gợi ý một giá trị ban đầu sai, lệch lớn dần gợi ý một tốc độ sai, và lệch ở cuối gợi ý một giới hạn sai.

::: figure fig:f5-16-rebuild-strip {fig=f5-16-rebuild-strip width=1 alt="Năm khung. a, một trang in có một phương trình, một bảng nhỏ và một đường cong, mỗi thứ được khoanh tròn. b, một tờ giấy có bốn dòng, trong đó một dòng là ô trống với dấu hỏi. c, một máy tính bỏ túi bên cạnh hàng đầu của một bảng. d, một đường liền và một đường đứt nét vẽ chồng lên nhau, tách ra ở giữa đường. e, vẫn hai đường ấy với một vòng tròn quanh điểm chúng tách ra."}
Dựng lại một mô hình trong năm bước. Bước cuối tiết kiệm nhiều thời gian nhất: nó hỏi hai đường cong tách nhau ở đâu, chứ không chỉ hỏi chúng có tách nhau không.
:::
:::

## Một cái bẫy và một lỗi nhỏ trong một bài báo tốt

*Cái bẫy.* Giả sử bạn bỏ sót số 10 nhỏ trong @eq:f5-16-paper-line và dùng lôgarit tự nhiên. Khi ấy bạn viết $\mathrm{e}$ thay cho 10, và đường đứt nét của @fig:f5-16-log-or-ln hiện ra. Nó cũng là một chữ S, và cũng đi qua điểm giữa ấy. Nhưng vào ngày 7 nó nói 61 xentimét, còn cây thì cao 18.

::: figure fig:f5-16-log-or-ln {fig=f5-16-log-or-ln width=1 alt="Chiều cao trung bình tính bằng xentimét từ 0 đến 280 theo số ngày từ 0 đến 90. Mười hai chấm đi lên theo hình chữ S, từ 18 vào ngày 7 đến 254,5 vào ngày 84. Một đường liền, tên là lôgarit thập phân, chạy sát các chấm, hơi thấp hơn chúng từ ngày 14 đến ngày 28. Một đường đứt nét, tên là lôgarit tự nhiên, thoải hơn nhiều: 49 vào ngày 0, 111 vào ngày 28, 227 vào ngày 84. Hai đường cắt nhau vào ngày 34, ở 127 xentimét."}
Một phương trình, đọc theo hai cách. Các chấm là chiều cao trung bình đo được [@reed1919]. Đường liền: với lôgarit cơ số 10, như các tác giả muốn nói. Đường đứt nét: với lôgarit tự nhiên.
:::

Ngôn ngữ của tập sách này là tốc độ thay đổi, nên hãy viết đường cong bằng ngôn ngữ ấy. Vì $10 = \mathrm{e}^{2.303}$, luỹ thừa $10^{-K(t-t_{1/2})}$ chính là $\mathrm{e}^{-r(t - t_{1/2})}$ với
$$ r = 2.303 \, K. $$ {#eq:f5-16-natural-rate}
Chương 4, Giới hạn của tăng trưởng, cho thấy đường cong này là nghiệm của
$$ \frac{\mathrm{d}h}{\mathrm{d}t} = r \, h \, \Bigl( 1 - \frac{h}{H} \Bigr). $$ {#eq:f5-16-growth-rule}

::: example ex:f5-16-two-constants (Hai hằng số cho một sự lớn lên)
Từ $K = \qty{0.0421}{d^{-1}}$ suy ra $r = 2.302585 \, K = \qty{0.0969}{d^{-1}}$. Một cây nhỏ mỗi ngày cao thêm gần 10 phần trăm chiều cao của nó. Ai đặt 0,0421 vào chỗ của $r$ trong tốc độ thì được đường đứt nét. Vậy bên cạnh đơn vị, một hằng số còn cần thêm một lời: nó đứng trong phương trình nào.
:::

*Lỗi nhỏ.* Bảng thứ nhất của bài báo ghi 169,50 xentimét cho ngày 42, còn bảng thứ hai chép lại giá trị ấy là 169,00. Số nào đúng? Bảng thứ nhất cũng in mức cao thêm của từng tuần, 38,50 sau chiều cao 131,00, và $131.00 + 38.50 = 169.50$. Các tác giả đã in cùng một sự kiện hai lần, theo hai cách, nên một thế kỉ sau bạn sửa được lỗi của họ. Hãy nhớ mẹo này.

## Vẫn đường cong ấy, và bây giờ hãy nhìn vào cây

Bạn đã chạy lại được mô hình. Nó có tốt không? Hãy nhìn hàng của ngày 21. Đường cong nói 55 xentimét, còn cây cao 68. Từ ngày 7 đến ngày 28, mọi chấm đều nằm trên đường. Reed và Holland hài lòng với sự ăn khớp ấy [@reed1919]. Một người đọc hôm nay, sau Chương 15, Phê phán mô hình, nhìn thấy một kiểu xếp trong phần còn lại. Bạn nói được điều này chỉ vì mô hình chạy được.

::: check chk:f5-16-first-difference
Bạn dựng lại một mô hình về một khuẩn lạc đang lớn. Đường cong của bạn bắt đầu ở con số đúng, đi lên quá chậm và kết thúc ở chiều cao đúng. Bạn kiểm tra phần nào trên tờ giấy của mình trước tiên?
:::

::: check chk:f5-16-same-letter
Một bài báo về bèo tấm cho "$K = 0.30$" trong một phương trình có $\log_{10}$. Một người bạn đặt $r = 0.30$ mỗi ngày vào $\mathrm{d}N/\mathrm{d}t = rN$. Trong bài báo, bèo mất bao lâu để tăng gấp đôi, và với người bạn ấy thì mất bao lâu?
:::

Bạn kiểm tra được việc mình làm vì các tác giả đã in mười hai chiều cao. Nếu họ chỉ in bức tranh thì sao?
