---
title: Số lá trên một cây
source: content/F1-biology-by-the-numbers/03-the-envelope/05-the-leaves-on-a-tree.md
source_hash: 09a6e979
translator: agent:f1-ch03
reviewed_by: ""
---

Giờ hãy ghép ba nước đi lại với nhau trên ví dụ chạy suốt, và xem một đáp số với một bề rộng trung thực đi ra ở đầu kia. Phép tách là bốn thừa số của @sec:split-into-factors. Các cặp ngoặc là các thấp và cao của @sec:a-low-and-a-high. Con số làm việc cho mỗi thừa số là trung bình nhân của @sec:the-geometric-mean. Nhân bốn con số làm việc để có ước lượng tốt nhất, và nhân bốn thấp và bốn cao để có khoảng. @fig:f1-03-leaves-strip dẫn ước lượng từ một nhánh con lên tới cả tán.

::: figure fig:f1-03-leaves-strip {fig=f1-03-leaves-strip width=1 alt="Sáu khung xếp thành hai hàng, mỗi hàng đọc từ trái sang phải, dựng ước lượng số lá trên một cây. Khung một: một nhánh con mang khoảng 40 lá. Khung hai: một nhánh nhỏ mang khoảng 20 nhánh con. Khung ba: một cành mang khoảng 20 nhánh. Khung bốn: cả cây mang khoảng 6 cành. Khung năm: bốn con số được nhân lại, 40 nhân 20 nhân 20 nhân 6. Khung sáu: đáp số, khoảng 100000 lá, với một khoảng từ khoảng 6000 tới khoảng 1500000."}
Ước lượng, mỗi lúc một lớp. Mỗi trong bốn khung đầu là một thừa số đoán dưới dạng một trung bình nhân: khoảng 40 lá trên một nhánh con, 20 nhánh con trên một nhánh, 20 nhánh trên một cành, 6 cành trên cây. Khung thứ năm nhân chúng; khung thứ sáu phát biểu đáp số, khoảng $10^5$ lá, với khoảng trung thực mà các phỏng đoán thấp và cao cho.
:::

::: estimate est:f1-03-leaves (Số lá trên một cây lớn)
Lấy trung bình nhân của thấp và cao của mỗi thừa số, từ @sec:a-low-and-a-high:
$$ N_1 = \sqrt{20 \times 80} = 40, \qquad N_2 = \sqrt{10 \times 40} = 20, $$
$$ N_3 = \sqrt{10 \times 40} = 20, \qquad N_4 = \sqrt{3 \times 12} = 6. $$
Đây là số lá trên một nhánh con, số nhánh con trên một nhánh, số nhánh trên một cành, và số cành trên cây. Tích của chúng là ước lượng tốt nhất cho số lá trên cây:
$$ N = 40 \times 20 \times 20 \times 6 = 9.6 \times 10^{4}, $$
khoảng một trăm nghìn lá, $1 \times 10^{5}$. Với khoảng, nhân bốn thấp cho cây nhỏ nhất đáng tin, và bốn cao cho cây lớn nhất:
$$ N_\mathrm{low} = 20 \times 10 \times 10 \times 3 = 6 \times 10^{3}, \qquad N_\mathrm{high} = 80 \times 40 \times 40 \times 12 = 1.5 \times 10^{6}. $$
Vậy đáp số trung thực là khoảng $10^{5}$ lá, đâu đó giữa $6 \times 10^{3}$ và $1.5 \times 10^{6}$, tức là, đại khái $10^{4}$ tới $10^{6}$.
:::

Có ba điều trong kết quả đó đáng dừng lại. Thứ nhất, ước lượng tốt nhất, $9.6 \times 10^{4}$, là trung bình nhân của tích thấp và tích cao: $\sqrt{(6 \times 10^{3}) \times (1.5 \times 10^{6})} = 9.6 \times 10^{4}$. Các trung bình nhân theo từng thừa số nhân lại thành trung bình nhân của cái toàn thể, vì trên thang các cỡ các vị trí chỉ việc cộng lại, như @rem:f1-03-log-midpoint đã cho thấy. Thứ hai, khoảng rộng, một hệ số khoảng mười về mỗi phía, vì bốn cặp ngoặc mỗi cái một hệ số ba hay bốn gộp lại thành một cặp ngoặc rộng. Bề rộng đó là trung thực: nó là cái mà việc đoán bốn thừa số mua cho bạn, và giả vờ có một đáp số hẹp hơn sẽ là độ chính xác giả. Thứ ba, dù rộng, ước lượng vẫn hữu ích. Nó nói số lá là khoảng một trăm nghìn, chắc chắn nhiều hơn một nghìn và chắc chắn ít hơn mười triệu. @fig:f1-03-estimate-range vẽ dải đó.

::: figure fig:f1-03-estimate-range {fig=f1-03-estimate-range width=0.85 alt="Một thang lôgarit của số lá, đánh dấu tại các luỹ thừa của mười từ mười mũ ba tới mười mũ bảy. Một dải tô bóng chạy từ thấp, khoảng 6000, tới cao, khoảng 1500000. Một điểm giữa dải đánh dấu ước lượng tốt nhất, khoảng 100000. Dải trải khoảng hai bậc của thang về mỗi phía điểm."}
Đáp số dưới dạng một dải. Ước lượng tốt nhất, khoảng $10^{5}$ lá, nằm ở giữa. Dải vươn từ tích các thấp tới tích các cao, khoảng $6 \times 10^{3}$ tới $1.5 \times 10^{6}$. Bề rộng là cái giá trung thực của bốn thừa số đoán, và dải vẫn ghim số đếm xuống khoảng một trăm nghìn.
:::

Điều này trả lời câu hỏi Dự đoán thứ nhất. Một cây lớn mang cỡ một trăm nghìn lá, không phải một nghìn và không phải mười triệu. Các số đếm trong tài liệu cho các cây lá rộng lớn chạy từ hàng chục nghìn tới vài trăm nghìn, bên trong dải, nên ước lượng từ chiếc ghế bành đứng vững. Giờ hãy làm một ước lượng của riêng bạn, về một thứ bạn có thể kiểm sau bằng cách đếm, để bạn học phương pháp đến gần tới đâu.

::: lab lab:f1-03-grains-in-a-jar (Số hạt trong một cái lọ) {kind=home kit=kitchen hazard=0 minutes=40 replicates=3 control="đếm một thìa thứ hai, được đong riêng, và kiểm rằng hai số đếm mỗi thìa khớp nhau" people=none}
*Câu hỏi.* Có bao nhiêu hạt gạo trong một cái lọ, và một ước lượng đến gần một số đếm tới đâu?

*Dự đoán của bạn.* Trước khi bạn đo bất cứ thứ gì, hãy đoán số hạt trong cả lọ dưới dạng một thấp và một cao, rồi lấy trung bình nhân của chúng làm ước lượng đơn của bạn. Viết cả ba ra. Đây là một phỏng đoán ghế bành thuần tuý, và bạn sẽ chấm nó sau.

::: safety
Bài thực hành này không có mối nguy. Đừng ăn gạo trực tiếp từ sàn nếu bạn làm đổ, và bỏ thức ăn lại vào lọ khi bạn làm xong.
:::

*Bạn cần.* Một cái lọ hoặc hộp trong suốt chứa đầy gạo, đậu khô hay đậu lăng, một cái thìa canh, một cái cốc nhỏ, và giấy để viết.

*Các bước.*

1. Tách số đếm thành hai thừa số: số hạt trong một thìa canh gạt bằng, và số thìa canh trong lọ. Đây là các thừa số bạn sẽ ước lượng rồi kiểm.
2. Ước lượng mỗi thừa số dưới dạng một thấp và một cao, và lấy trung bình nhân của mỗi cái. Nhân hai trung bình nhân để có một ước lượng cho cả lọ. Viết nó ra bên cạnh phỏng đoán ghế bành đầu tiên của bạn.
3. Giờ hãy đo. Đếm số hạt trong một thìa canh gạt bằng bằng tay. Làm việc này ba lần, với ba thìa riêng, và lấy số đếm thấp nhất và cao nhất làm thấp và cao của bạn cho số hạt mỗi thìa.
4. Tìm số thìa canh trong lọ bằng cách múc lọ ra từng lớp gạt bằng và đếm số thìa, hoặc bằng cách đo thể tích của lọ và thể tích của thìa rồi chia.
5. Nhân số hạt mỗi thìa đo được với số thìa đo được để có một tổng đếm được, mang một thấp và một cao đi từ bước 3.

*Phân tích.* Giờ bạn có hai con số: một ước lượng, làm trước khi đếm, và một số đếm. Chấm ước lượng bằng tỉ số của hai cái, ước lượng chia cho số đếm. Một tỉ số giữa khoảng một phần ba và ba nghĩa là ước lượng rơi vào trong vòng một hệ số ba, đó là một ước lượng Fermi tốt. Nói xem khoảng của ước lượng của bạn có chồng lên khoảng của số đếm không; nếu có, hai cái khớp nhau. Nếu tỉ số xa một, hãy tìm thừa số bạn đoán tệ nhất và nói nó lệch bao nhiêu.

*Điều có thể sai.* Các hạt lắng xuống và nén lại, nên một thìa múc từ trên có thể chứa ít hơn một thìa từ sâu trong lọ; hãy khuấy trước mỗi lần múc. Một thìa đầy vun chứa nhiều hơn hẳn một thìa gạt bằng, nên hãy gạt bằng mỗi thìa bằng một con dao. Đối chứng, một thìa thứ hai được đong, cho bạn biết số đếm mỗi thìa của bạn dao động bao nhiêu. Lỗi lớn nhất thường là số thìa trong lọ, không phải số hạt mỗi thìa, nên hãy đo bước đó cẩn thận.

*Tiếp theo.* Hãy lặp lại với một loại hạt khác, đậu thay cho gạo, và dự đoán trước số đếm sẽ đổi ra sao. Hạt lớn hơn nghĩa là ít hạt mỗi thìa hơn nhưng cùng số thìa mỗi lọ, nên số đếm sẽ giảm theo tỉ lệ với thể tích của hạt. Hãy kiểm xem có vậy không.
:::

Bài thực hành dạy một điều mà một ước lượng không thể tự dạy: nó đã đến gần tới đâu. Qua nhiều lần chấm như vậy bạn xây một cảm giác về phỏng đoán nào an toàn và phỏng đoán nào lung lay, và các cặp ngoặc của bạn thắt lại một cách trung thực. Mục tiếp theo cho phép kiểm còn lại, cái bạn có thể dùng khi không có số đếm nào khả dĩ: một ước lượng thứ hai, độc lập, của cùng đại lượng.

::: check chk:f1-03-carry-range
Trong ước lượng số lá, cặp ngoặc của thừa số đơn nào rộng nhất theo tỉ số, và việc giảm nửa bề rộng của thừa số đó, bằng cách nhìn một cành thật, sẽ đổi bề rộng của đáp số cuối ra sao?
:::

::: check chk:f1-03-score-ratio
Ước lượng lọ của bạn là $4 \times 10^{4}$ hạt và số đếm của bạn là $7 \times 10^{4}$. Hãy tính tỉ số chấm, và nói xem đây có được tính là một ước lượng Fermi tốt không và vì sao.
:::
