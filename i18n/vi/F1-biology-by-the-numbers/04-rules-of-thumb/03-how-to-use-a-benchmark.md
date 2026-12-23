---
title: Cách dùng một con số mốc
source: content/F1-biology-by-the-numbers/04-rules-of-thumb/03-how-to-use-a-benchmark.md
source_hash: 66567a3e
translator: agent:f1-ch04
reviewed_by: ""
---

Một con số mốc kiếm được chỗ của nó theo hai cách. Thứ nhất, nó bắt một tuyên bố sai. Bạn gặp một con số, đặt nó bên cạnh con số mốc bạn giữ, và nếu hai con số cách nhau nhiều hệ số, một trong hai là sai. Thứ hai, nó bắt đầu một ước lượng. Bạn nối vài con số mốc lại và đạt tới một đáp số thô cho điều chưa ai nói cho bạn. Phần này làm từng việc một, và trả lời hai câu hỏi bạn đã dự đoán.

Hãy bắt đầu với câu hỏi dự đoán thứ nhất. Một tiêu đề nói cơ thể chứa "số tế bào vi khuẩn nhiều gấp mười lần tế bào người." Bạn giữ hai con số mốc: khoảng \qty{3e13}{} tế bào người và khoảng \qty{3.8e13}{} vi khuẩn trong một cơ thể tham chiếu [@sender2016]. Hai số đếm xấp xỉ bằng nhau, gần một trên một. Vậy tỉ số trong tiêu đề lớn gấp khoảng mười lần. Câu chuyện mười trên một cũ, lặp lại suốt hàng chục năm, chưa bao giờ được đo cẩn thận; phép đếm cẩn thận đã sửa nó (@sec:the-number-in-the-news). Một người đọc giữ hai con số mốc bắt được lỗi trong một khoảnh khắc.

Giờ tới câu hỏi dự đoán thứ hai, và cú bắt rõ ràng nhất. Một tuyên bố là "một vi khuẩn làm một triệu phân tử protein mỗi giây." Hãy đặt nó cạnh hai con số mốc: một *E. coli* có khoảng ba triệu protein, và nó nhân đôi trong khoảng hai mươi phút. Để nhân đôi, nó phải dựng khoảng ba triệu protein trong hai mươi phút, nên tốc độ thật của nó thấp xa dưới một triệu mỗi giây.

::: example ex:f1-04-protein-rate (Một vi khuẩn có làm được một triệu protein mỗi giây không?)
Một *E. coli* chứa khoảng \qty{3e6}{} protein và nhân đôi trong khoảng \qty{20}{min}, tức \qty{1200}{s} [@milo2015]. Để nhân đôi số protein của nó trong thời gian đó, nó dựng chúng với một tốc độ khoảng
$$ k_\mathrm{p} = \frac{\qty{3e6}{}}{\qty{1200}{s}} = \qty{2500}{1/s}. $$
Vậy một *E. coli* đang lớn làm khoảng hai tới ba nghìn protein mỗi giây, không phải một triệu. Tuyên bố lớn quá một hệ số
$$ \frac{\qty{1e6}{1/s}}{\qty{2500}{1/s}} = 400. $$
Một con số mốc bạn giữ trong đầu, đặt cạnh tuyên bố, cho thấy trong một dòng rằng tuyên bố sai quá hơn hai bậc độ lớn.
:::

@fig:f1-04-sanity-check vẽ cú bắt. Trên một trục các luỹ thừa của mười, tốc độ thật và tốc độ được tuyên bố nằm cách nhau hơn hai nấc. Khoảng cách đó là cả điểm cốt. Một con số mốc không cần chính xác để bắt một tuyên bố, vì một tuyên bố sai thường sai theo các bậc độ lớn, không phải theo một phần trăm cẩn thận. Một con số mốc tốt tới một hệ số hai là đủ để bắt một lỗi của một hệ số bốn trăm.

::: figure fig:f1-04-sanity-check {fig=f1-04-sanity-check width=0.85 alt="Một trục ngang các protein làm mỗi giây, đánh dấu theo luỹ thừa của mười từ một trăm tới mười triệu. Một chấm ở khoảng hai nghìn năm trăm được ghi nhãn tốc độ thật, tính từ các con số mốc: ba triệu protein dựng trong hai mươi phút. Một chấm ở một triệu được ghi nhãn tuyên bố. Một ngoặc giữa hai chấm trải khoảng hai nấc rưỡi luỹ thừa của mười và được ghi nhãn một hệ số bốn trăm. Tuyên bố nằm xa về bên phải của tốc độ thật, nên con số mốc bắt nó ngay lập tức."}
Một tuyên bố sai bị bắt bằng hai con số mốc. Tốc độ thật, từ ba triệu protein dựng trong hai mươi phút, nằm gần \qty{2500}{1/s}. Tuyên bố \qty{1e6}{1/s} nằm cao hơn hai nấc. Khoảng cách là lỗi.
:::

Cách dùng thứ hai là dựng một ước lượng. Ở đây các con số mốc không phải một phép thử mà là một kho khởi đầu. Bạn gọi tên các hệ số bạn cần, với tới bộ số lấy mỗi hệ số, rồi nhân. Đây là lối tính nhẩm mặt sau phong bì của [[fermi-estimate>|ước lượng Fermi]], và khi một hệ số chưa chắc bạn phỏng đoán nó với một giới hạn thấp và một giới hạn cao rồi lấy [[geometric-mean>|trung bình nhân]] của chúng, như chương sau trình bày. Ước lượng dưới đây dùng bốn con số mốc cùng một lúc để tính một thứ khó đo trực tiếp: một vi khuẩn lớn nhanh cần bao nhiêu ribosome.

::: estimate est:f1-04-ribosome-count (Một *E. coli* đang lớn cần bao nhiêu ribosome?)
Một *E. coli* lớn nhanh phải dựng mọi protein của nó trong một thời gian nhân đôi. Hãy gọi tên các hệ số, và lấy mỗi hệ số từ bộ con số mốc. Tế bào chứa khoảng $N_\mathrm{p} = \qty{3e6}{}$ protein [@milo2013]. Một protein trung bình dài khoảng $N_\mathrm{aa} = \qty{300}{aa}$ [@milo2015]. Một ribosome dựng ở khoảng $k_\mathrm{r} = \qty{20}{aa/s}$ [@milo2015]. Thời gian nhân đôi là khoảng $t = \qty{1200}{s}$ [@schaechter1958]. Trong một lần nhân đôi các ribosome phải dựng $N_\mathrm{p}$ protein, mỗi protein cần $N_\mathrm{aa} / k_\mathrm{r}$ giây thời gian ribosome, nên số ribosome là khoảng
$$ N_\mathrm{r} = \frac{N_\mathrm{p} \, N_\mathrm{aa}}{k_\mathrm{r} \, t} = \frac{\qty{3e6}{} \times \qty{300}{aa}}{\qty{20}{aa/s} \times \qty{1200}{s}} \approx \qty{4e4}{}. $$
Vậy một *E. coli* lớn nhanh cần cỡ bốn mươi nghìn ribosome. Các số đếm đo được chạy từ khoảng \qty{1e4}{} khi lớn chậm tới khoảng \qty{7e4}{} khi lớn nhanh [@milo2015], nên ước lượng từ bốn con số mốc rơi vào trong khoảng thật. Đáp số tốt tới khoảng một hệ số hai, mà đó là tất cả những gì một ước lượng từ con số mốc hứa hẹn.
:::

Đây là khuôn mẫu của cả tập sách. Hãy giữ vài con số đáng tin; với tới chúng để kiểm một tuyên bố, hoặc nối chúng để đạt tới một đáp số. Giờ hãy kiểm một con số mốc bằng chính tay bạn.

::: lab lab:f1-04-count-cells (Đếm số tế bào trong một quả táo bằng một cái cân bếp) {kind=home kit=kitchen adult=true hazard=1 minutes=30 replicates=3 people=none}
Cân cả một quả táo trên một cái cân bếp, theo gam. Lấy quả táo như phần lớn là nước, nên mật độ của nó khoảng \qty{1}{g/mL}, và tính thể tích của nó theo xentimét khối. Một tế bào dự trữ của thực vật lớn hơn một tế bào của bạn. Lấy nó như một khối lập phương cạnh khoảng \qty{20}{\micro m}, nên thể tích của nó khoảng \qty{8000}{\micro m^3}, một con số mốc theo tinh thần @sec:the-twenty-to-know. Cắt quả táo để nhìn phần thịt, và thấy nó dựng từ nhiều hạt nhỏ xíu. Tính số tế bào bằng thể tích quả táo chia cho thể tích một tế bào. Bạn nên đạt tới một con số gần \qty{1e13}{}, gần số đếm tế bào người trong cả một cơ thể. Lặp lại với hai quả nữa, viết cả ba số đếm, và nói chúng trải bao nhiêu bậc độ lớn. Nói bạn đã dùng con số mốc nào, và đáp số của bạn có nằm trong một hệ số mười của số đếm tế bào cơ thể ở @sec:the-twenty-to-know hay không.

::: safety
Một người lớn cắt quả táo bằng dao bất kì. Đừng ăn quả táo sau khi bạn đã cầm nắm nó cho hoạt động này. Rửa tay và thớt sau đó.
:::
:::

::: check chk:f1-04-catch-claim
Một trang web nói một tế bào người chứa "một nghìn tỉ phân tử protein." Bạn đặt con số mốc nào bên cạnh nó, và tuyên bố sai khoảng bao nhiêu lần?
:::

::: check chk:f1-04-start-estimate
Bạn muốn ước lượng có bao nhiêu phân tử nước trong một *E. coli*. Hai con số mốc nào từ @sec:the-twenty-to-know bạn sẽ với tới trước nhất, và vì sao?
:::

::: check chk:f1-04-factor-two
Ước lượng ribosome chỉ tốt tới khoảng một hệ số hai, thế mà nó vẫn bắt một tuyên bố sai một hệ số bốn trăm. Vì sao một con số mốc thô là đủ để bắt một lỗi lớn?
:::
