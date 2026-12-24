---
title: Nuôi sống bằng khuếch tán
source: content/F1-biology-by-the-numbers/07-surface-to-volume/03-feeding-by-diffusion.md
source_hash: 4a2b68b5
translator: agent:f1-ch07
reviewed_by: ""
---

Một tế bào không có bơm và không có máu chuyển thức ăn của nó theo cách duy nhất mà một giọt hở có thể: bằng khuếch tán. Mỗi phân tử lang thang, bị va đập chỗ này chỗ kia bởi các phân tử xung quanh, và theo thời gian nó trôi từ nơi đông sang nơi thưa. Cuộc lang thang này mang sẵn một cái giá trong nó. [[diffusion-time>|thời gian khuếch tán]], thời gian một phân tử cần để lan một khoảng cách, không tăng theo khoảng cách. Nó tăng theo bình phương khoảng cách.

Tập C1 gặp định luật này cho một protein, và Chương 8, bước đi chậm, dựng nó lên từng bước và ghim con số xuống. Ở đây ta chỉ cần cỡ và dạng của nó. Thời gian $t$ để lan một khoảng cách $L$ là khoảng
$$ t \approx \frac{L^2}{D}, $$ {#eq:f1-07-diffusion-time}
trong đó $D$ là hệ số khuếch tán, một con số mốc cho biết một phân tử cho trước lan nhanh ra sao trong một môi trường cho trước. Với một phân tử thức ăn nhỏ như đường hoặc oxy trong nước, $D$ khoảng $\qty{1000}{\micro m^2/s}$. Con số đó đúng tới một thừa số mười và là tất cả những gì ta cần.

Bình phương là toàn bộ câu chuyện. Mỗi lần khoảng cách tăng mười lần, thời gian tăng một trăm lần. @fig:f1-07-chapter-map đặt chặng này cạnh hai chặng trước; định luật đứng sau nó quyết định một tế bào vươn được xa đến đâu.

::: example ex:f1-07-crossing-times (Mất bao lâu để băng qua một tế bào, và một cơ thể)
Đặt vài khoảng cách vào @eq:f1-07-diffusion-time với $D = \qty{1000}{\micro m^2/s}$. Để băng qua một vi khuẩn, $L = \qty{1}{\micro m}$, mất $t \approx 1/1000 = \qty{1e-3}{s}$, một phần nghìn giây. Để băng qua một tế bào của bạn, $L = \qty{20}{\micro m}$, mất $t \approx 400/1000 = \qty{0.4}{s}$. Để băng qua một milimet, $L = \qty{1}{mm} = \qty{1000}{\micro m}$, mất $t \approx \qty{1e6}{\micro m^2} / \qty{1000}{\micro m^2/s} = \qty{1000}{s}$, khoảng mười bảy phút. Để băng qua mười xentimet, chiều rộng của một cơ quan, sẽ mất $\qty{1e9}{s}$, hơn ba mươi năm.
:::

Vậy khuếch tán nhanh khi băng qua một tế bào và vô vọng khi băng qua một cơ thể. Một phân tử băng qua một vi khuẩn trong một phần nghìn giây và một tế bào của bạn trong chưa đầy một giây. Để băng qua vài xentimet nó sẽ cần cả một đời người. Không cơ thể lớn nào có thể chờ thức ăn của mình lâu đến thế, và đó là lý do bạn có tim và máu, còn một vi khuẩn thì không cần cái nào.

## Một tế bào phải nhỏ cỡ nào?

Biến định luật thành một kích thước. Một tế bào chỉ sống khi thức ăn đến được giữa nó nhanh bằng tốc độ giữa nó đốt thức ăn. Một tế bào hoạt động dùng hết oxy trong thể tích của chính nó trong khoảng một giây tới một phút. Để khuếch tán theo kịp, thời gian băng qua tế bào phải không dài hơn khoảng đó. Đặt thời gian băng qua ở đầu ngắn hơn và giải ra chiều rộng.

::: estimate est:f1-07-diffusion-limit (Một tế bào phải nhỏ cỡ nào để nuôi sống bằng khuếch tán)
Đặt thời gian băng qua của @eq:f1-07-diffusion-time bằng thời gian một tế bào có thể chờ thức ăn, khoảng $t = \qty{10}{s}$ cho một tế bào hoạt động, với $D = \qty{1000}{\micro m^2/s}$. Giải ra chiều rộng:
$$ L = \sqrt{D\,t} \approx \sqrt{\qty{1000}{\micro m^2/s} \times \qty{10}{s}} = \sqrt{\qty{1e4}{\micro m^2}} = \qty{100}{\micro m}. $$
Vậy một tế bào tự nuôi sống bằng khuếch tán phải giữ dưới khoảng \qty{100}{\micro m} ngang, và một tế bào đói hơn, đốt hết dự trữ trong một giây, phải giữ dưới khoảng \qty{30}{\micro m}. Đúng tới một thừa số mười, giới hạn nằm đâu đó dưới một milimet. Phần lớn tế bào rộng từ \qty{1}{} đến \qty{20}{\micro m}, nằm sâu trong giới hạn, và điều này không phải ngẫu nhiên: một tế bào quá lớn để nuôi phần giữa thì không sống.
:::

Giữ hai con số cạnh nhau. Tỉ lệ diện tích bề mặt trên thể tích ở @sec:surface-over-volume nói một cơ thể lớn có ít da so với khối lượng. Thời gian khuếch tán nói rằng ngay cả thức ăn đã băng qua được da cũng không thể vươn xa vào trong. Một tế bào đơn lớn thua ở cả hai mặt: quá ít da, và quá xa tới giữa. Lối thoát là không làm một tế bào đơn lớn chút nào. Mục sau cho thấy những lối mà một cơ thể chọn.

## Nhìn thấy nó trong một củ khoai tây

Bạn có thể xem giới hạn khuếch tán trong một thứ rau củ. Một củ khoai tây chật kín tế bào, và màu thực phẩm len vào giữa và vào trong chúng chậm, giống cách thức ăn len vào một tế bào. Ngâm các khối lập phương ba kích thước trong cùng một màu trong cùng một thời gian, rồi cắt chúng ra. Màu đến cùng một độ sâu ở cả ba, vì màu chẳng biết gì về kích thước của khối. Thứ khác nhau là bao nhiêu lõi nhạt còn sót lại.

::: lab lab:f1-07-potato-cubes (Khối khoai tây trong màu thực phẩm) {kind=home kit=kitchen adult=true hazard=1 minutes=40 days=1 replicates=3 control="một khối mỗi kích thước để trong nước lã, cắt cùng lúc với các khối còn lại" people=none}
*Câu hỏi.* Ngâm các khối khoai tây \qty{1}{}, \qty{2}{} và \qty{3}{cm} trong màu thực phẩm một ngày, rồi cắt đôi mỗi khối. Vành màu sâu bằng nhau trên cả ba. Khối nào có tỉ lệ thể tích bị nhuộm màu lớn nhất, và vì sao?

*Dự đoán của bạn.* Trước khi bắt đầu, hãy ghi lại khối nào bạn nghĩ sẽ trông xanh suốt nhất, và phần nào của mỗi khối bạn dự kiến bị nhuộm màu.

::: safety
Một người lớn cắt khoai tây, cả thành khối lẫn cắt đôi ở cuối. Dao sắc, nên giữ ngón tay tránh xa và cắt trên thớt. Màu thực phẩm làm ố tay, quần áo và mặt bàn: mặc đồ cũ và lau chỗ đổ ngay. Không ăn khoai tây sau buổi thực hành. Rửa tay trước và sau.
:::

*Bạn cần.* Từ bếp: hai hoặc ba củ khoai tây to, màu thực phẩm đậm, một cái thước có milimet, một con dao, một cái thớt, bốn cái cốc hoặc bát nhỏ, và nước.

*Các bước.*

1. Một người lớn cắt các khối vuông hết mức bạn làm được: ba khối \qty{1}{cm}, ba khối \qty{2}{cm} và ba khối \qty{3}{cm}. Gọt sao cho các cạnh phẳng.
2. Pha một màu đậm: nhiều giọt trong một ít nước, đủ ngập các khối. Chia đều vào ba cốc để mỗi khối ngâm trong cùng một màu đậm.
3. Cho một khối mỗi kích thước vào cốc màu riêng. Cho thêm một khối mỗi kích thước vào một cốc nước lã: đây là đối chứng.
4. Để chúng một ngày ở nơi mát. Nhấc từng khối ra, thấm khô, và một người lớn cắt đôi nó.
5. Dùng thước, đo độ sâu của vành màu ở giữa một mặt cắt. Làm vậy trên từng khối và từng đối chứng.

*Phân tích.* Vành nên sâu khoảng bằng nhau $x$ trên cả ba kích thước. Tính tỉ lệ bị nhuộm màu của mỗi khối. Một khối cạnh $a$ giữ một lõi nhạt cạnh $a - 2x$, nên tỉ lệ bị nhuộm màu là
$$ 1 - \left(\frac{a - 2x}{a}\right)^3. $$
Với một vành $x = \qty{3}{mm}$, khối \qty{1}{cm} bị nhuộm màu suốt, khối \qty{2}{cm} giữ một lõi nhỏ, và khối \qty{3}{cm} phần lớn vẫn nhạt. Khối nhỏ thắng vì nó có nhiều da nhất so với thể tích, bài học của @sec:surface-over-volume trong một cái bát.

*Điều gì có thể sai.* Vành không có mép sắc nét, nên hãy chọn một sắc xanh và giữ nó cho mọi khối. Dao kéo màu lê qua chỗ cắt, nên lau dao giữa các khối. Một khối có cạnh không đều ăn màu nhanh hơn ở một góc, nơi hai mặt gặp nhau.

*Dọn dẹp.* Khoai tây bỏ vào rác bếp, không đổ xuống bồn. Rửa cốc và lau thớt.

*Tiếp theo.* Cắt một khối thành tám khối nhỏ trước khi ngâm, và ngâm một khối nguyên cùng kích thước bên cạnh. Sau một ngày, đống nào xanh suốt hơn?
:::

::: misconception mis:f1-07-big-cube-deeper
Nhiều người trông đợi khối lớn thấm màu sâu hơn, vì nó ngâm trong nhiều chất lỏng hơn. Không phải vậy. Mỗi phân tử màu lang thang trong cùng một củ khoai tây và chẳng cảm nhận gì về kích thước của khối. Vành sâu bằng nhau trên mọi khối; chỉ tỉ lệ lõi nhạt thay đổi. Độ sâu do thời gian và môi trường ấn định, không phải do kích thước của khối. Các khối của @lab:f1-07-potato-cubes cho thấy điều đó.
:::

::: check chk:f1-07-cross-a-millimetre
Dùng @eq:f1-07-diffusion-time với $D = \qty{1000}{\micro m^2/s}$, một phân tử thức ăn mất khoảng bao lâu để băng qua \qty{2}{mm}? Vì sao điều này loại trừ một tế bào sống đơn ở kích thước đó, chỉ được nuôi bằng khuếch tán?
:::

::: check chk:f1-07-two-reasons
Một tế bào đơn lớn gặp rắc rối vì hai lý do riêng biệt cùng lúc. Hãy nêu cả hai, một từ @sec:surface-over-volume và một từ mục này.
:::
