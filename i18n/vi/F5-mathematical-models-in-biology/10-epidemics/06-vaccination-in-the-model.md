---
title: Tiêm chủng trong mô hình
source: content/F5-mathematical-models-in-biology/10-epidemics/06-vaccination-in-the-model.md
source_hash: "4061566c"
translator: agent:f5-ch10
reviewed_by: ""
---

Hãy trở lại ngôi trường bịa ra, vào hôm trước ngày có dịch. Một loại vaccine đã tới được một số người. Người được vaccine che chở chưa hề mắc bệnh, nhưng đối với mô hình thì chỉ một điều đáng kể: không ai lây cho họ được. Vậy họ không bắt đầu trong ô $S$ mà ở phía những người đã khỏi. Một [[vaccine>]] làm ô $S$ nhỏ đi mà không cần ai mắc bệnh.

Bạn đã biết độ lớn của $S$ quyết định điều gì. Nếu ngày đầu $S$ nằm dưới $N/R_0$, không đợt dịch nào lớn lên. Gọi tỉ lệ người có miễn dịch lúc đầu là $v$. Khi ấy $S$ là $(1 - v)N$, và điều kiện $(1 - v)N < N/R_0$ cho

$$ v > 1 - \frac{1}{R_0}. $$

Với $R_0 = 2$ thì đó là một nửa. Trên mức ấy căn bệnh vẫn có thể làm vài người mắc, nhưng mỗi ca để lại chưa tới một ca, và chuỗi lây đứt. Khi ấy những người *không* có miễn dịch cũng được che chở, nhờ những người có miễn dịch ở quanh họ. Đó là [[herd-immunity>|miễn dịch cộng đồng]]: một bức tường do những người khác dựng nên. @fig:f5-10-immune-share vẽ điều kiện ấy.

::: figure fig:f5-10-immune-share {fig=f5-10-immune-share width=1 alt="Phần a: tỉ lệ miễn dịch ở ngưỡng theo R không từ 1 đến 20. Đường cong bắt đầu ở 0, đi qua 0,50 ở 2, 0,80 ở 5, 0,92 ở 12 và 0,94 ở 18. Một dải từ 12 đến 18 ghi bệnh sởi, giá trị hay được trích dẫn. Phần b: tỉ lệ nhiễm trong tất cả mọi người theo tỉ lệ miễn dịch lúc đầu, với R không bằng 2. Đường liền giảm từ 0,80 ở 0 xuống 0,36 ở 0,3 và về 0 ở 0,5. Một đường thẳng đứt nét, ghi chỉ người miễn dịch là thoát bệnh, giảm từ 0,80 về 0 ở 1. Khoảng giữa hai đường ghi được người khác che."}
(a) Tỉ lệ người phải có miễn dịch để một đợt dịch không thể lớn lên. (b) Một tỉ lệ dưới ngưỡng làm được gì, với $R_0 = 2$. Nếu không có sự che chở của người khác thì đường đứt nét sẽ đúng.
:::

::: example ex:f5-10-indirect (Ba người trong mười người)
Giả sử lúc đầu 30 phần trăm ngôi trường có miễn dịch, và $R_0 = 2$. Với 70 phần trăm còn lại, đợt dịch diễn ra như thể $R_0$ là $0.7 \times 2 = 1.4$. Phương trình của quy mô cuối cùng, $z = 1 - e^{-1.4 z}$, cho 0,51 đối với nhóm này. Trong cả 1 000 người, $0.7 \times 0.51 = 0.36$ bị nhiễm, tức 360 người.

Khi không ai có miễn dịch, con số là 797. Trong 300 người có miễn dịch, khoảng 239 người đáng lẽ đã mắc bệnh, nên phần họ giữ được cho chính mình là bớt đi 239 ca. Mức giảm là 439. 200 ca kia được tránh khỏi ở những người *không* có miễn dịch.
:::

Đây là câu trả lời cho câu hỏi thứ ba ở phần Hãy dự đoán: ba phần mười có miễn dịch, và hơn một nửa số ca biến mất.

## Bệnh sởi

Bệnh sởi dễ truyền từ người này sang người khác. Trong nhiều chục năm, sách giáo khoa trích dẫn các giá trị $R_0$ từ 12 đến 18. Những bài tổng quan về các giá trị đo được lại thấy một khoảng rộng hơn nhiều, tuỳ nơi và tuỳ phương pháp [@guerra2017; @fu2026]. Đó không phải là chuyện tai tiếng. $R_0$ thuộc về một căn bệnh *trong một dân số*, với trường học và nhà cửa của nó, không thuộc về một mầm bệnh trong ống nghiệm.

Hãy lấy 15 làm ví dụ. Mô hình đòi $1 - 1/15 = 0.933$, tức hơn 93 phần trăm phải có miễn dịch. Một vaccine không che chở được từng người một. Ở Hoa Kỳ, cơ quan y tế công cộng nêu mức 97 phần trăm cho hai mũi vaccine sởi, và 93 phần trăm cho một mũi [@cdcmeaslesvaccine]. Nếu cứ 100 người tiêm thì 97 người được che chở, tỉ lệ cần tiêm là $0.933/0.97 = 0.962$. Với một mũi, nó sẽ là $0.933/0.93 = 1.004$, nhiều hơn tất cả mọi người. Trong mô hình này, mỗi đứa trẻ một mũi thì không chặn được một căn bệnh có $R_0 = 15$, còn hai mũi thì được.

Đừng coi những con số này là quy tắc cho một đất nước thật. Công thức dựa trên sự tiếp xúc đồng đều. Nếu những người không có miễn dịch sống gần nhau, trong một ngôi làng hay một ngôi trường, thì một đợt dịch vẫn có thể lớn lên ở đó, dù tính cả nước thì đã trên mức cần có [@fine2011].

Trong thực tế điều gì đã xảy ra? Ở Anh và xứ Wales, từ năm 1958 đến năm 1967, trung bình mỗi năm các bác sĩ báo cáo khoảng 412 000 ca sởi. Vaccine có mặt năm 1968, và một vaccine thứ hai, ngừa chung sởi, quai bị và rubella, có mặt năm 1988 [@govukvaccines]. Từ năm 1990 đến năm 1999, mỗi năm có khoảng 8 200 ca báo cáo, ít hơn năm mươi lần [@ukhsameasles]. Bạn sẽ thấy toàn bộ chuỗi số liệu ở mục sau, với một điều bất ngờ trong đó.

::: check chk:f5-10-share-needed
Một căn bệnh có $R_0 = 4$. Tỉ lệ nào phải có miễn dịch? Tỉ lệ nào phải được tiêm, nếu vaccine che chở 90 trong 100 người?
:::

::: check chk:f5-10-not-wasted
Một thị trấn có $R_0 = 2$ đạt tỉ lệ miễn dịch 40 phần trăm, không phải mức 50 mà nó muốn. "Vậy là công cốc cả," một uỷ viên hội đồng nói. Hãy dùng @fig:f5-10-immune-share (b) để trả lời.
:::
